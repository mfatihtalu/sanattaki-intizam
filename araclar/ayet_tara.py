#!/usr/bin/env python3
"""Tanzil metninden aday ayetleri çıkarır: düşünme/akletme/bakma davetleri ve yeminler.

Kullanım:
    python araclar/ayet_tara.py                   # ciktilar/aday_ayetler.csv
    python araclar/ayet_tara.py --kart-durumu     # her adayın bir karta girip girmediğini de yaz

Kalıplar (eşleştirme harekesiz metin üzerinde yapılır, bkz. ortak.arapca_sade):
  tefekkur   efelâ / e-fe-lem / e-ve-lem + tefekkür fiili   (hiç düşünmez misiniz?)
  akil       efelâ / e-fe-lem / e-ve-lem + akıl fiili       (hiç akletmez misiniz?)
  nazar      efelâ / e-fe-lem / e-ve-lem + nazar fiili      (hiç bakmazlar mı?)
  basar      efelâ / e-fe-lem / e-ve-lem + basar fiili      (hiç görmez misiniz?)
  la_uksimu  "lâ uksimu" (yemin ederim ki)
  tallahi    "tallâhi" (Allah'a andolsun)
  lamruk     "le'amruke" (ömrüne andolsun)
  rab        "fe-ve-rabbike", "belâ ve rabbî", "î ve rabbî", "fe-ve-rabbi" (Rabb'e yemin)
  vav_kasem  ayet başında (veya kesik harflerden / "kellâ"dan sonra) "ve" + mecrur isim

Bu bir aday listesidir; konuşanın kim olduğu (Allah mı, insan mı) ve vav'ın gerçekten yemin
olup olmadığı elle karara bağlanır (bkz. notlar/ayet-derlemesi.md). Ara kalıp için ayrıca
Quranic Arabic Corpus'un biçimbilimsel etiketleriyle denetim yapılabilir.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

import ortak

SORU = r"(?:^|\s)ا(?:ف|و)(?:لا|لم)\s+(?:\S+\s+)?"
DESENLER = {
    "tefekkur": re.compile(SORU + r"[تي]تفكرو(?:ن|ا)\b"),
    "akil": re.compile(SORU + r"[تي]عقلون\b"),
    "nazar": re.compile(SORU + r"[تي]نظرو(?:ن|ا)\b"),
    "basar": re.compile(SORU + r"[تي]بصرون\b"),
    "la_uksimu": re.compile(r"(?:^|\s)(?:ف|و)?لا اقسم\b"),
    "tallahi": re.compile(r"(?:^|\s)(?:و)?تالله\b"),
    "lamruk": re.compile(r"(?:^|\s)لعمرك\b"),
    "rab": re.compile(r"(?:^|\s)(?:فلا وربك|فوربك|فورب|(?:بلي|اي|بل) وربي)\b"),
}

KASRA, KASRATAN, SEDDE = "ِ", "ٍ", "ّ"
_HAREKE_SON = re.compile("[ً-ٰٟۖ-ۭ]+$")


def _mecrur_mu(kelime: str) -> bool:
    """Kelimenin son harfi kesreli mi (veya elif-i maksure ile bitiyor mu)?"""
    son = re.findall("[ً-ْ]", kelime[-4:])
    if son and son[-1] in (KASRA, KASRATAN):
        return True
    yalin = ortak.arapca_sade(kelime)
    return yalin.endswith("ي") and kelime.rstrip().endswith(("ىٰ", "ى"))


def _kesik_harf_mi(kelime: str) -> bool:
    yalin = ortak.arapca_sade(kelime)
    return 1 <= len(yalin) <= 5 and "ٓ" in kelime and not kelime.startswith("وَ")


EDAT = ("وما", "ومن", "ولا", "واذا", "وان", "ولقد", "وفي", "وعلي", "والي", "وحتي", "ولدي", "وهذا",
        "والذي", "والتي")
CEVAP = re.compile(r"^(?:ان|انك|انه|انما|انكم|لقد|ل)")


def _bas_kelimeler(sure: int, ayet: int, metin: str) -> tuple[list[str], bool]:
    """Besmeleyi, kesik harfleri ve 'kellâ'yı atlar. (kalan kelimeler, 'kellâ' ile mi başlıyor)"""
    _, metin = ortak.besmeleyi_ayir(sure, ayet, metin)
    kelimeler = metin.split()
    kella = False
    if kelimeler and (_kesik_harf_mi(kelimeler[0]) or ortak.arapca_sade(kelimeler[0]) == "كلا"):
        kella = ortak.arapca_sade(kelimeler[0]) == "كلا"
        kelimeler = kelimeler[1:]
    while kelimeler and kelimeler[0] in ("ۚ", "ۖ", "ۗ", "ۛ", "ۙ", "ۘ"):
        kelimeler = kelimeler[1:]
    return kelimeler, kella


def vav_mecrur_mu(sure: int, ayet: int, metin: str) -> tuple[bool, bool, int]:
    """(ayet 've' + mecrur isimle mi başlıyor, 've-el-' biçiminde mi, kelime sayısı)"""
    kelimeler, _ = _bas_kelimeler(sure, ayet, metin)
    if not kelimeler:
        return False, False, 0
    k = kelimeler[0]
    yalin = ortak.arapca_sade(k)
    if not k.startswith("وَ") or yalin in EDAT:
        return False, False, len(kelimeler)
    return _mecrur_mu(k), yalin.startswith("وال"), len(kelimeler)


def tara(tanzil: dict) -> list[dict]:
    """Liste kalıpları doğrudan aranır. Vav-ı kasem adayı 've' + mecrur isimle başlayan ayettir ve şu
    durumlardan birinde sayılır: (a) surenin ilk iki ayetinde, (b) önceki bir-iki ayet de yeminse (zincir),
    (c) 'kellâ' ile başlıyorsa, (d) 've-el-' ile başlayan kısa (en çok 5 kelime) bir ayetse ve ardından
    yemin ya da yemin cevabı (inne..., le...) geliyorsa."""
    satirlar = []
    yemin: set[tuple[int, int]] = set()
    for (sure, ayet), metin in sorted(tanzil.items()):
        yalin = ortak.arapca_sade(metin)
        kaliplar = [ad for ad, desen in DESENLER.items() if desen.search(yalin)]
        if "la_uksimu" in kaliplar:
            yemin.add((sure, ayet))
        aday, harfli, uzunluk = vav_mecrur_mu(sure, ayet, metin)
        if aday:
            _, kella = _bas_kelimeler(sure, ayet, metin)
            sonraki = tanzil.get((sure, ayet + 1), "")
            sonraki_aday = vav_mecrur_mu(sure, ayet + 1, sonraki)[0] if sonraki else False
            sonraki_cevap = bool(CEVAP.match(ortak.arapca_sade(sonraki))) if sonraki else False
            if (ayet <= 2 or (sure, ayet - 1) in yemin or (sure, ayet - 2) in yemin or kella
                    or (harfli and uzunluk <= 5 and (sonraki_aday or sonraki_cevap))):
                kaliplar.append("vav_kasem")
                yemin.add((sure, ayet))
        for kalip in kaliplar:
            satirlar.append({"sure": sure, "ayet": ayet, "kalip": kalip})
    return satirlar


def kart_kapsami() -> dict[tuple[int, int], str]:
    kapsam = {}
    kartlar, _ = ortak.kartlari_yukle()
    for k in kartlar:
        if k.tur != "ayet":
            continue
        s, a = k.veri.get("sure", {}).get("numara"), k.veri.get("ayetler", {})
        for n in range(a.get("baslangic", 0), a.get("bitis", -1) + 1):
            kapsam[(s, n)] = k.id
    return kapsam


def main() -> int:
    ortak.utf8_cikti()
    ap = argparse.ArgumentParser(description="Tanzil metninden aday ayetleri çıkarır.")
    ap.add_argument("--cikti", default=str(ortak.KOK / "ciktilar" / "aday_ayetler.csv"))
    ap.add_argument("--kart-durumu", action="store_true", help="Adayın hangi karta girdiğini de yaz")
    args = ap.parse_args()

    tanzil = ortak.tanzil_yukle()
    if tanzil is None:
        print(f"Tanzil metni bulunamadı: {ortak.tanzil_yolu()}")
        return 1
    satirlar = tara(tanzil)
    kapsam = kart_kapsami() if args.kart_durumu else {}
    for s in satirlar:
        s["kart"] = kapsam.get((s["sure"], s["ayet"]), "")

    cikti = Path(args.cikti)
    cikti.parent.mkdir(parents=True, exist_ok=True)
    with open(cikti, "w", encoding="utf-8-sig", newline="") as f:
        alanlar = ["sure", "ayet", "kalip"] + (["kart"] if args.kart_durumu else [])
        w = csv.DictWriter(f, fieldnames=alanlar, extrasaction="ignore")
        w.writeheader()
        w.writerows(satirlar)

    sayac: dict[str, int] = {}
    for s in satirlar:
        sayac[s["kalip"]] = sayac.get(s["kalip"], 0) + 1
    print(f"✓ {len(satirlar)} aday → {ortak.goreli(cikti)}")
    print("  " + ", ".join(f"{k} {v}" for k, v in sayac.items()))
    if args.kart_durumu:
        print(f"  karta girmeyen: {sum(1 for s in satirlar if not s['kart'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
