#!/usr/bin/env python3
"""Kartları ve bağlantıları doğrular.

Kullanım:
    python araclar/dogrula.py                 # rapor + hata varsa çıkış kodu 1
    python araclar/dogrula.py --uyarilar-hata # uyarıları da hata say

Denetlenenler:
  * Her kart kendi türünün şemasına uyuyor mu? (sema/*.schema.json)
  * id benzersiz mi, dosya adı id ile uyumlu mu?
  * 'onayli' kartta açık doğrulama notu kalmış mı?
  * Kaynak anahtarları kaynakca.bib içinde var mı?
  * Bağlantı türü tanımlı mı, dışlanan türlerden mi, kart türleri uygun mu?
  * Bağlantı hakem onayları yeterli mi? (yasa ile yasa dışı kart arasındaki bağlantı:
    biri 'bilim', biri 'ilahiyat' veya 'risale' alanından iki onay)
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass, field

from jsonschema import Draft202012Validator

import ortak
from ortak import Baglanti, Kart, goreli


# --- Şema hatalarını Türkçeleştirme ---------------------------------------

def _sema_hatasi_metni(h, liste: bool = False) -> str:
    parcalar = list(h.absolute_path)
    if liste and parcalar and isinstance(parcalar[0], int):
        parcalar[0] = f"#{parcalar[0] + 1}"  # bağlantı dosyalarında 1'den başlayan sıra
    yol = "/".join(str(p) for p in parcalar) or "(kök)"
    v = h.validator
    if v == "required":
        m = re.search(r"'(.+?)' is a required property", h.message)
        alan = m.group(1) if m else h.message
        return f"{yol}: zorunlu alan eksik: '{alan}'"
    if v == "additionalProperties":
        m = re.findall(r"'([^']+)'", h.message)
        return f"{yol}: tanımsız alan: {', '.join(m) or h.message} (yazım hatası olabilir)"
    if v == "enum":
        izinli = ", ".join(str(x) for x in h.validator_value)
        return f"{yol}: izin verilmeyen değer {h.instance!r}; izin verilenler: {izinli}"
    if v == "const":
        return f"{yol}: değer {h.validator_value!r} olmalı (bulunan: {h.instance!r})"
    if v == "type":
        adlar = {"string": "metin", "integer": "tam sayı", "array": "liste", "object": "sözlük",
                 "null": "boş (null)", "boolean": "evet/hayır", "number": "sayı"}
        bulunan = {type(None): "null", str: "string", int: "integer", list: "array", dict: "object",
                   bool: "boolean", float: "number"}.get(type(h.instance), type(h.instance).__name__)
        beklenen = h.validator_value if isinstance(h.validator_value, list) else [h.validator_value]
        return (f"{yol}: tür hatası: {' veya '.join(adlar.get(b, b) for b in beklenen)} bekleniyordu, "
                f"{adlar.get(bulunan, bulunan)} bulundu")
    if v == "pattern":
        return f"{yol}: biçim hatası: {h.instance!r} beklenen kalıba uymuyor ({h.validator_value})"
    if v == "minItems":
        return f"{yol}: en az {h.validator_value} öğe olmalı"
    if v == "minLength":
        return f"{yol}: boş bırakılamaz"
    if v == "uniqueItems":
        return f"{yol}: tekrarlanan öğe var"
    if v in ("minimum", "maximum"):
        return f"{yol}: değer aralık dışında ({h.instance!r})"
    return f"{yol}: {h.message}"


@dataclass
class Rapor:
    hatalar: list[str] = field(default_factory=list)
    uyarilar: list[str] = field(default_factory=list)
    kartlar: list[Kart] = field(default_factory=list)
    baglantilar: list[Baglanti] = field(default_factory=list)
    acik_not: int = 0
    baglanti_onay: dict = field(default_factory=dict)  # (konum) -> bool
    kuran: dict | None = None  # (sure, ayet) -> Arapça metin (kaynaklar/kuran-metni.yaml)
    kuran_eksik: list = field(default_factory=list)  # önbellekte olmayan (sure, ayet)

    def hata(self, m: str) -> None:
        self.hatalar.append(m)

    def uyari(self, m: str) -> None:
        self.uyarilar.append(m)


# --- Kart denetimleri ------------------------------------------------------

def _ayet_araligi(kart_id: str) -> tuple[int, int] | None:
    m = re.match(r"^ayet\.[a-z0-9-]+\.(\d+)(?:-(\d+))?$", kart_id or "")
    if not m:
        return None
    bas = int(m.group(1))
    return bas, int(m.group(2) or bas)


def kartlari_denetle(rapor: Rapor, registry, bib: set[str] | None, kuran) -> dict[str, Kart]:
    dogrulayicilar = {
        tur: Draft202012Validator(ortak.sema_oku(f"{tur}.schema.json"), registry=registry)
        for tur in ortak.KART_TURLERI
    }
    kartlar, yukleme_hatalari = ortak.kartlari_yukle()
    for h in yukleme_hatalari:
        rapor.hata(h)
    rapor.kartlar = kartlar

    kimlikler: dict[str, Kart] = {}
    for kart in kartlar:
        konum = goreli(kart.yol)
        v = kart.veri

        # 1) Şema
        for h in sorted(dogrulayicilar[kart.tur].iter_errors(v), key=lambda e: list(e.absolute_path)):
            rapor.hata(f"{konum}: {_sema_hatasi_metni(h)}")

        kid = v.get("id")
        if not isinstance(kid, str):
            continue

        # 2) id benzersizliği ve dosya adı
        if kid in kimlikler:
            rapor.hata(f"{konum}: id '{kid}' zaten kullanılıyor ({goreli(kimlikler[kid].yol)})")
        else:
            kimlikler[kid] = kart
        onek = f"{kart.tur}."
        if kid.startswith(onek):
            beklenen = kid[len(onek):]
            if kart.yol.stem != beklenen:
                rapor.hata(f"{konum}: dosya adı id ile uyuşmuyor; beklenen '{beklenen}.yaml'")

        # 3) İki dillilik
        for alan in ("ad", "oz"):
            if isinstance(v.get(alan), dict) and not v[alan].get("en"):
                rapor.uyari(f"{konum}: '{alan}' alanında İngilizce ('en') eksik")

        # 4) Durum ve açık notlar
        notlar = v.get("dogrulama_notlari") or []
        rapor.acik_not += len(notlar)
        onayli = v.get("durum") == "onayli"
        if onayli and notlar:
            rapor.hata(f"{konum}: 'onayli' kartta {len(notlar)} açık doğrulama notu var")

        # 5) Kaynakça
        if bib is None:
            rapor.uyari("kaynaklar/kaynakca.bib bulunamadı; kaynak anahtarları denetlenmedi")
            bib = set()  # uyarıyı bir kez ver
        elif bib:
            for anahtar in v.get("kaynaklar") or []:
                if anahtar not in bib:
                    (rapor.hata if onayli else rapor.uyari)(
                        f"{konum}: kaynak anahtarı '{anahtar}' kaynakca.bib içinde yok"
                    )

        # 6) Türe özgü kurallar
        if kart.tur == "ayet":
            ayetler = v.get("ayetler") or {}
            bas, bit = ayetler.get("baslangic"), ayetler.get("bitis")
            if isinstance(bas, int) and isinstance(bit, int):
                if bit < bas:
                    rapor.hata(f"{konum}: ayetler.bitis, baslangic'tan küçük olamaz")
                aralik = _ayet_araligi(kid)
                if aralik and aralik != (bas, bit):
                    rapor.hata(f"{konum}: id'deki ayet aralığı {aralik} ile 'ayetler' alanı ({bas}, {bit}) uyuşmuyor")
                sure_no = (v.get("sure") or {}).get("numara")
                if isinstance(sure_no, int) and 1 <= sure_no <= 114:
                    sayi = ortak.AYET_SAYILARI[sure_no - 1]
                    if bit > sayi:
                        rapor.hata(f"{konum}: {sure_no}. sure {sayi} ayettir; {bit}. ayet yok")
                    elif kuran is not None:
                        eksik = [(sure_no, a) for a in range(bas, bit + 1) if (sure_no, a) not in kuran]
                        rapor.kuran_eksik.extend(eksik)
                        if eksik and v.get("durum") == "onayli":
                            rapor.hata(f"{konum}: Arapça metni önbellekte olmayan ayet(ler): {ortak.ayet_listesi(eksik)}")
            meal_metni = (v.get("meal") or {}).get("metin") or ""
            for sorun in ortak.vurgu_konumlari(meal_metni, v.get("vurgu") or [])[1]:
                (rapor.uyari if "birden çok" in sorun else rapor.hata)(f"{konum}: {sorun}")
            dolu = sum(1 for t in v.get("tefsir_notlari") or [] if t.get("not"))
            if v.get("durum") in ("incelemede", "onayli") and dolu < 2:
                rapor.hata(f"{konum}: incelemeye/onaya gönderilmeden önce en az iki tefsir notu doldurulmalı (dolu: {dolu})")

        elif kart.tur == "risale":
            if onayli and not v.get("orijinal_ifade"):
                rapor.hata(f"{konum}: 'onayli' Risale kartında orijinal ifade boş olamaz")
            if onayli and not (v.get("yer") or {}).get("baski"):
                rapor.hata(f"{konum}: 'onayli' Risale kartında baskı bilgisi zorunlu")
            for alan in ("temsil", "hakikat"):
                if onayli and (v.get(alan) or {}).get("dayanak") == "ekip_ozeti":
                    rapor.uyari(f"{konum}: '{alan}' hâlâ ekip özetine dayanıyor; mümkünse metne bağlayın")
            # Cümle kimlikleri (K-016)
            if onayli and v.get("orijinal_ifade") and not (v.get("yer") or {}).get("metin_id"):
                rapor.hata(f"{konum}: 'onayli' Risale kartında orijinal ifadenin cümle kimliği (yer.metin_id) zorunlu")
            for alan in ("temsil", "hakikat"):
                bolum = v.get(alan) or {}
                if onayli and bolum.get("dayanak") == "kaynak_metin" and not bolum.get("metin_id"):
                    rapor.hata(f"{konum}: '{alan}' metne dayanıyorsa onay için cümle kimliği ({alan}.metin_id) zorunlu")

        elif kart.tur == "mucize":
            # Esas kaynaklar: Kur'an, 19. Mektup, 20. Söz İkinci Makam (K-009)
            ry = v.get("risale_yeri") or {}
            esas_risale = ry.get("eser") in ("19_mektup", "20_soz_ikinci_makam")
            if not (v.get("kuran_atiflari") or esas_risale):
                rapor.hata(f"{konum}: mucize kartı esas kaynaklardan en az birine dayanmalı: "
                           "'kuran_atiflari' veya 'risale_yeri' (19. Mektup / 20. Söz, İkinci Makam)")
            if onayli and ry and not (ry.get("bolum") and ry.get("baski")):
                rapor.hata(f"{konum}: 'onayli' mucize kartında Risale'deki bölüm ve baskı bilgisi zorunlu")

            rivayetler = v.get("rivayetler") or []
            if ry.get("eser") == "19_mektup" and not rivayetler:
                rapor.uyari(f"{konum}: 19. Mektup'un andığı rivayetleri ve râvileri 'rivayetler' alanına işleyin")
            if any(r.get("sihhat") == "belirlenmedi" for r in rivayetler) and onayli:
                rapor.uyari(f"{konum}: sıhhati belirlenmemiş rivayet var (onayı engellemez; bilgi için)")
            if rivayetler and all(r.get("sihhat") in ("zayif", "mevzu") for r in rivayetler):
                rapor.uyari(f"{konum}: bütün rivayetler zayıf veya mevzu olarak işaretli")

            # Teknoloji ufku (K-010)
            ufuk = v.get("ufuk") or {}
            if onayli and ufuk.get("dayanak") == "kaynak_metin" and not ufuk.get("alinti"):
                rapor.hata(f"{konum}: ufkun dayanağı 'kaynak_metin' ise onay için Risale'den kısa bir alıntı ('alinti') zorunlu")
            # Cümle kimlikleri (K-016)
            if onayli and ufuk.get("alinti") and not ufuk.get("metin_id"):
                rapor.hata(f"{konum}: 'onayli' mucize kartında ufuk alıntısının cümle kimliği (ufuk.metin_id) zorunlu")
            if onayli and esas_risale and not ry.get("metin_id"):
                rapor.hata(f"{konum}: 'onayli' mucize kartında Risale'deki yerin cümle kimliği (risale_yeri.metin_id) zorunlu")

    return kimlikler


# --- Bağlantı denetimleri ---------------------------------------------------

def _gereken_onay(tur_k: str, tur_h: str) -> str:
    yasa_k, yasa_h = tur_k == "yasa", tur_h == "yasa"
    if yasa_k and yasa_h:
        return "bilim"
    if yasa_k != yasa_h:
        return "capraz"
    return "ilahiyat"


def _onay_yeterli(gereken: str, alanlar: set[str]) -> bool:
    ilahiyat = bool(alanlar & {"ilahiyat", "risale"})
    if gereken == "bilim":
        return "bilim" in alanlar
    if gereken == "ilahiyat":
        return ilahiyat
    return "bilim" in alanlar and ilahiyat


def baglantilari_denetle(rapor: Rapor, registry, kimlikler: dict[str, Kart]) -> None:
    turler_dosyasi = ortak.yaml_oku(ortak.BAGLANTI_TURLERI)
    turler = turler_dosyasi.get("turler") or {}
    dislanan = turler_dosyasi.get("dislanan_turler") or {}
    dogrulayici = Draft202012Validator(ortak.sema_oku("baglanti.schema.json"), registry=registry)

    dosyalar, yukleme_hatalari = ortak.baglantilari_yukle()
    for h in yukleme_hatalari:
        rapor.hata(h)

    gorulen: dict[tuple, str] = {}
    for yol, icerik in dosyalar:
        sema_hatalari = list(dogrulayici.iter_errors(icerik))
        for h in sema_hatalari:
            rapor.hata(f"{goreli(yol)} {_sema_hatasi_metni(h, liste=True)}")
        if not isinstance(icerik, list):
            continue
        for sira, veri in enumerate(icerik):
            if not isinstance(veri, dict):
                continue
            b = Baglanti(yol, sira, veri)
            rapor.baglantilar.append(b)
            k, hd, tur = veri.get("kaynak"), veri.get("hedef"), veri.get("tur")

            if tur in dislanan:
                rapor.hata(f"{b.konum}: '{tur}' bilerek dışlanmış bir bağlantı türü. Gerekçe: {dislanan[tur]}")
                continue
            if tur not in turler:
                rapor.hata(f"{b.konum}: tanımsız bağlantı türü '{tur}' (bkz. sema/baglanti_turleri.yaml)")
                continue
            tanim = turler[tur]

            if k == hd:
                rapor.hata(f"{b.konum}: bir kart kendisine bağlanamaz")
            eksik = [x for x in (k, hd) if x not in kimlikler]
            for x in eksik:
                rapor.hata(f"{b.konum}: '{x}' id'li kart bulunamadı")
            if eksik:
                continue

            tur_k, tur_h = kimlikler[k].tur, kimlikler[hd].tur
            if tur_k not in tanim.get("kaynak_turleri", []):
                rapor.hata(f"{b.konum}: '{tur}' bağlantısının kaynağı {tanim['kaynak_turleri']} türünden olmalı ({tur_k} verildi)")
            if tur_h not in tanim.get("hedef_turleri", []):
                rapor.hata(f"{b.konum}: '{tur}' bağlantısının hedefi {tanim['hedef_turleri']} türünden olmalı ({tur_h} verildi)")
            zorunlu = tanim.get("kuran_zorunlu")
            if zorunlu and veri.get("kuran") != zorunlu:
                rapor.hata(f"{b.konum}: '{tur}' bağlantısı yalnızca '{zorunlu}' dayanağıyla kurulabilir")
            # Risale metnine dayanan bağlantıda cümle kimliği (K-016)
            if (veri.get("kuran") == "kaynak_metin" and "risale" in (tur_k, tur_h)
                    and not veri.get("metin_id")):
                mesaj = f"{b.konum}: Risale metnine dayanan bağlantıda cümle kimliği (metin_id) eksik"
                (rapor.hata if veri.get("onaylar") else rapor.uyari)(mesaj)

            anahtar = (k, hd, tur) if tanim.get("yonlu", True) else (*sorted((k, hd)), tur)
            if anahtar in gorulen:
                rapor.hata(f"{b.konum}: aynı bağlantı zaten var ({gorulen[anahtar]})")
            else:
                gorulen[anahtar] = b.konum

            alanlar = {o.get("alan") for o in veri.get("onaylar") or []}
            rapor.baglanti_onay[b.konum] = _onay_yeterli(_gereken_onay(tur_k, tur_h), alanlar)


# --- Ana akış ---------------------------------------------------------------

def dogrula() -> Rapor:
    rapor = Rapor()
    registry = ortak.sema_kaydi()
    bib = ortak.kaynakca_anahtarlari()
    yol = ortak.goreli(ortak.KURAN_METNI)
    try:
        kuran, _ = ortak.kuran_metni_yukle()
        if kuran is None:
            rapor.uyari(f"Kur'an metni önbelleği bulunamadı ({yol}); slaytlarda Arapça metin çıkmaz.")
    except ValueError as h:
        kuran = None
        rapor.hata(f"Kur'an metni önbelleği okunamadı: {h}")
    rapor.kuran = kuran
    kimlikler = kartlari_denetle(rapor, registry, bib, kuran)
    baglantilari_denetle(rapor, registry, kimlikler)
    if rapor.kuran_eksik:
        rapor.uyari(
            f"Kur'an metni önbelleğinde {len(set(rapor.kuran_eksik))} ayet eksik; bu ayetlerin slaytında "
            f"Arapça metin çıkmaz. Claude, quran.ai fetch_quran (ar-uthmani-hafs) ile alıp {yol} "
            f"dosyasına eklemeli: {ortak.ayet_listesi(rapor.kuran_eksik)}"
        )
    return rapor


def raporu_yazdir(rapor: Rapor) -> None:
    tur_say = Counter(k.tur for k in rapor.kartlar)
    durum_say = Counter(k.durum for k in rapor.kartlar)
    onayli_bag = sum(1 for v in rapor.baglanti_onay.values() if v)

    print("Nizam Atlası — doğrulama raporu")
    print("=" * 40)
    print(f"Kartlar      : {len(rapor.kartlar)}  (" + ", ".join(f"{t} {tur_say.get(t, 0)}" for t in ortak.KART_TURLERI) + ")")
    print(f"Durum        : " + ", ".join(f"{d} {durum_say.get(d, 0)}" for d in ortak.DURUM_SIRASI))
    print(f"Açık not     : {rapor.acik_not}")
    print(f"Bağlantılar  : {len(rapor.baglantilar)}  (hakem onayı tamam {onayli_bag}, bekleyen {len(rapor.baglanti_onay) - onayli_bag})")
    print()
    if rapor.hatalar:
        print(f"HATALAR ({len(rapor.hatalar)})")
        for h in rapor.hatalar:
            print(f"  ✗ {h}")
        print()
    if rapor.uyarilar:
        print(f"UYARILAR ({len(rapor.uyarilar)})")
        for u in rapor.uyarilar:
            print(f"  ! {u}")
        print()
    if not rapor.hatalar:
        print("✓ Hata yok.")


def main() -> int:
    ortak.utf8_cikti()
    ap = argparse.ArgumentParser(description="Kartları ve bağlantıları doğrular.")
    ap.add_argument("--uyarilar-hata", action="store_true", help="Uyarıları da hata say")
    args = ap.parse_args()
    rapor = dogrula()
    raporu_yazdir(rapor)
    if rapor.hatalar or (args.uyarilar_hata and rapor.uyarilar):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
