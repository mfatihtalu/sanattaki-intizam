"""Ortak yardımcılar: kartları, bağlantıları, şemaları ve kaynakçayı yükler.

Bütün dosyalar UTF-8 olarak okunur. Windows'ta Türkçe sistem kod sayfası (cp1254)
nedeniyle oluşabilecek bozulmaların önüne geçmek için açık 'encoding' kullanılır.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

KOK = Path(__file__).resolve().parent.parent
SEMA_DIZINI = KOK / "sema"
KART_DIZINI = KOK / "kartlar"
BAGLANTI_DIZINI = KOK / "baglantilar"
KAYNAKCA = KOK / "kaynaklar" / "kaynakca.bib"
BAGLANTI_TURLERI = SEMA_DIZINI / "baglanti_turleri.yaml"

KART_TURLERI = ("yasa", "ayet", "mucize", "risale")
DURUM_SIRASI = {"taslak": 0, "incelemede": 1, "onayli": 2}


def utf8_cikti() -> None:
    """Konsol çıktısını UTF-8'e çevirir (Windows konsolu ve yönlendirilmiş çıktı için)."""
    for akis in (sys.stdout, sys.stderr):
        try:
            akis.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def goreli(yol: Path) -> str:
    try:
        return yol.resolve().relative_to(KOK).as_posix()
    except ValueError:
        return str(yol)


def _tarihleri_metne_cevir(deger):
    """YAML tırnaksız tarihleri date nesnesine çevirir; şemalar metin beklediği için geri çeviririz."""
    if isinstance(deger, (_dt.date, _dt.datetime)):
        return deger.isoformat()
    if isinstance(deger, dict):
        return {k: _tarihleri_metne_cevir(v) for k, v in deger.items()}
    if isinstance(deger, list):
        return [_tarihleri_metne_cevir(v) for v in deger]
    return deger


def yaml_oku(yol: Path):
    with open(yol, encoding="utf-8") as f:
        return _tarihleri_metne_cevir(yaml.safe_load(f))


@dataclass
class Kart:
    yol: Path
    veri: dict

    @property
    def id(self) -> str | None:
        return self.veri.get("id")

    @property
    def tur(self) -> str:
        """Kartın türü, bulunduğu klasörden belirlenir."""
        return self.yol.parent.name

    @property
    def ad(self) -> str:
        ad = self.veri.get("ad") or {}
        return ad.get("tr") or self.id or self.yol.stem

    @property
    def durum(self) -> str:
        return self.veri.get("durum", "taslak")


@dataclass
class Baglanti:
    yol: Path
    sira: int
    veri: dict

    @property
    def konum(self) -> str:
        return f"{goreli(self.yol)} #{self.sira + 1}"


def kartlari_yukle() -> tuple[list[Kart], list[str]]:
    kartlar: list[Kart] = []
    hatalar: list[str] = []
    if KART_DIZINI.exists():
        for dizin in sorted(p for p in KART_DIZINI.iterdir() if p.is_dir()):
            if dizin.name not in KART_TURLERI:
                hatalar.append(
                    f"{goreli(dizin)}: tanımsız kart klasörü (izin verilenler: {', '.join(KART_TURLERI)})"
                )
                continue
            for yol in sorted(list(dizin.glob("*.yaml")) + list(dizin.glob("*.yml"))):
                try:
                    veri = yaml_oku(yol)
                except yaml.YAMLError as e:
                    hatalar.append(f"{goreli(yol)}: YAML okunamadı: {e}")
                    continue
                if not isinstance(veri, dict):
                    hatalar.append(f"{goreli(yol)}: kart 'anahtar: değer' biçiminde bir sözlük olmalı")
                    continue
                kartlar.append(Kart(yol, veri))
    return kartlar, hatalar


def baglantilari_yukle() -> tuple[list[tuple[Path, object]], list[str]]:
    """Her bağlantı dosyasını ham hâliyle döndürür (şema doğrulaması dogrula.py'de)."""
    dosyalar: list[tuple[Path, object]] = []
    hatalar: list[str] = []
    if BAGLANTI_DIZINI.exists():
        for yol in sorted(list(BAGLANTI_DIZINI.glob("*.yaml")) + list(BAGLANTI_DIZINI.glob("*.yml"))):
            try:
                dosyalar.append((yol, yaml_oku(yol)))
            except yaml.YAMLError as e:
                hatalar.append(f"{goreli(yol)}: YAML okunamadı: {e}")
    return dosyalar, hatalar


def sema_oku(ad: str) -> dict:
    with open(SEMA_DIZINI / ad, encoding="utf-8") as f:
        return json.load(f)


def sema_kaydi():
    """Şemalar arası $ref çözümlemesi için kayıt (ör. 'ortak.schema.json#/$defs/durum')."""
    from referencing import Registry, Resource
    from referencing.jsonschema import DRAFT202012

    kaynaklar = []
    for yol in sorted(SEMA_DIZINI.glob("*.schema.json")):
        with open(yol, encoding="utf-8") as f:
            icerik = json.load(f)
        kaynaklar.append((yol.name, Resource.from_contents(icerik, default_specification=DRAFT202012)))
    return Registry().with_resources(kaynaklar)


def kaynakca_anahtarlari() -> set[str] | None:
    if not KAYNAKCA.exists():
        return None
    metin = KAYNAKCA.read_text(encoding="utf-8")
    return set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", metin))


# --- Tanzil (Kur'an metni) -------------------------------------------------

def vurgu_konumlari(metin: str, vurgular: list[str]) -> tuple[list[tuple[int, int, int]], list[str]]:
    """Ayet kartındaki 'vurgu' ifadelerinin mealdeki yerleri: (başlangıç, bitiş, sıra) listesi
    (başlangıca göre sıralı) ve sorunlar.

    İfade yalnız kelime sınırında eşleşir ("aya", "araya" içinde aranmaz). Uzun ifadeler önce
    yerleşir; kısa ifade, uzunların kapladığı yerin dışındaki ilk geçişini alır (ör. "on geceye"
    ile "geceye" aynı mealde ayrı yerleri boyar)."""
    konumlar, sorunlar, dolu = [], [], []
    for i in sorted(range(len(vurgular)), key=lambda j: -len(vurgular[j])):
        ifade = vurgular[i]
        gecisler = [m.span() for m in re.finditer(r"(?<!\w)" + re.escape(ifade) + r"(?!\w)", metin)]
        if not gecisler:
            sorunlar.append(f"vurgu mealde aynen geçmiyor: '{ifade}'")
            continue
        bos = [(b, s) for b, s in gecisler if all(s <= b2 or b >= s2 for b2, s2 in dolu)]
        if not bos:
            sorunlar.append(f"vurgu başka bir vurgunun içinde kalıyor: '{ifade}'")
            continue
        if len(bos) > 1:
            sorunlar.append(f"vurgu mealde birden çok geçiyor, ilki renklenir: '{ifade}'")
        dolu.append(bos[0])
        konumlar.append((*bos[0], i))
    konumlar.sort()
    return konumlar, sorunlar


def tanzil_yolu() -> Path:
    """Varsayılan: <depo>/veri/tanzil/quran-uthmani.txt
    Sunucuda ham veri depo dışında duruyorsa NIZAM_VERI ortam değişkeniyle gösterin,
    ör. NIZAM_VERI=D:\\nizam\\veri
    """
    veri = Path(os.environ.get("NIZAM_VERI", KOK / "veri"))
    return veri / "tanzil" / "quran-uthmani.txt"


_HAREKE = re.compile("[ؐ-ًؚ-ٰٟۖ-ۭـ]")
_HARF_BIRLESTIR = str.maketrans({"ٱ": "ا", "أ": "ا", "إ": "ا",
                                 "آ": "ا", "ى": "ي"})


def arapca_sade(metin: str) -> str:
    """Arama için sadeleştirir: harekeleri ve Kur'an işaretlerini siler, elif ve ya biçimlerini birleştirir.
    Yalnızca eşleştirmede kullanılır; slayta giden metin her zaman Tanzil'deki hâliyle kalır."""
    return _HAREKE.sub("", metin).translate(_HARF_BIRLESTIR)


def besmeleyi_ayir(sure: int, ayet: int, metin: str) -> tuple[str | None, str]:
    """Tanzil metni, Fâtiha ve Tevbe dışındaki her surenin 1. ayetinin başına besmeleyi yazar.
    Mushaftaki gibi ayrı göstermek için (besmele, ayetin kendisi) döndürür; metne dokunulmaz,
    yalnızca ilk dört kelime ayrılır. Besmele yoksa (None, metin)."""
    if ayet != 1 or sure in (1, 9):
        return None, metin
    kelimeler = metin.split(" ")
    if len(kelimeler) > 4 and arapca_sade(" ".join(kelimeler[:4])) == "بسم الله الرحمن الرحيم":
        return " ".join(kelimeler[:4]), " ".join(kelimeler[4:])
    return None, metin


# Her surenin ayet sayısı (Hafs, toplam 6236). Numarasız Tanzil metninde satırları sure:ayet'e
# eşlemek için. 2026-12-04'te Tanzil dosyasındaki 113 sure başıyla (besmeleli ilk ayet) karşılaştırıldı.
AYET_SAYILARI = (
    7, 286, 200, 176, 120, 165, 206, 75, 129, 109, 123, 111, 43, 52, 99, 128, 111, 110, 98, 135,
    112, 78, 118, 64, 77, 227, 93, 88, 69, 60, 34, 30, 73, 54, 45, 83, 182, 88, 75, 85,
    54, 53, 89, 59, 37, 35, 38, 29, 18, 45, 60, 49, 62, 55, 78, 96, 29, 22, 24, 13,
    14, 11, 11, 18, 12, 12, 30, 52, 52, 44, 28, 28, 20, 56, 40, 31, 50, 40, 46, 42,
    29, 19, 36, 25, 22, 17, 19, 26, 30, 20, 15, 21, 11, 8, 8, 19, 5, 8, 8, 11,
    11, 8, 3, 9, 5, 4, 7, 3, 6, 3, 5, 4, 5, 6,
)


# --- Kur'an metni önbelleği (quran.ai, K-017) -------------------------------

KURAN_METNI = KOK / "kaynaklar" / "kuran-metni.yaml"
_YALNIZ_ARAPCA = re.compile(r"^[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿ ]+$")


def kuran_metni_yukle(yol: Path | None = None) -> tuple[dict[tuple[int, int], str] | None, dict]:
    """Ayet kartlarının Arapça metni: kaynaklar/kuran-metni.yaml.

    Metin quran.ai bağlayıcısından (fetch_quran, ar-uthmani-hafs) Claude tarafından olduğu gibi
    aktarılır; burada değiştirilmez. Dönüş: ({(sure, ayet): metin}, üst bilgi). Dosya yoksa
    (None, {}). Anahtar, ayet numarası veya metin bozuksa ValueError."""
    yol = yol or KURAN_METNI
    if not yol.exists():
        return None, {}
    veri = yaml_oku(yol) or {}
    ust = {k: v for k, v in veri.items() if k != "ayetler"}
    sorunlar, metin = [], {}
    for anahtar, deger in (veri.get("ayetler") or {}).items():
        m = re.fullmatch(r"(\d+):(\d+)", str(anahtar))
        if not m:
            sorunlar.append(f"geçersiz anahtar '{anahtar}' (beklenen 'sure:ayet')")
            continue
        sure, ayet = int(m.group(1)), int(m.group(2))
        if not (1 <= sure <= 114 and 1 <= ayet <= AYET_SAYILARI[sure - 1]):
            sorunlar.append(f"'{anahtar}': böyle bir ayet yok")
            continue
        if not isinstance(deger, str) or not _YALNIZ_ARAPCA.match(deger):
            sorunlar.append(f"'{anahtar}': metin boş veya Arapça dışı karakter içeriyor")
            continue
        metin[(sure, ayet)] = deger
    for alan in ("kaynak", "baski"):
        if not ust.get(alan):
            sorunlar.append(f"üst bilgide '{alan}' eksik")
    if sorunlar:
        raise ValueError(f"{goreli(yol)}: " + "; ".join(sorunlar))
    return metin, ust


def ayet_listesi(ayetler: list[tuple[int, int]]) -> str:
    """[(51, 1), (51, 2), (52, 4)] → '51:1-2, 52:4' (quran.ai fetch_quran'a verilecek biçim)."""
    parcalar, sirali = [], sorted(set(ayetler))
    i = 0
    while i < len(sirali):
        sure, bas = sirali[i]
        son = bas
        while i + 1 < len(sirali) and sirali[i + 1] == (sure, son + 1):
            i += 1
            son += 1
        parcalar.append(f"{sure}:{bas}" if bas == son else f"{sure}:{bas}-{son}")
        i += 1
    return ", ".join(parcalar)


def tanzil_yukle(yol: Path | None = None) -> dict[tuple[int, int], str] | None:
    """Tanzil metnini {(sure, ayet): metin} olarak yükler. Dosya yoksa None döner.

    İki biçim tanınır ('#' ile başlayan satırlar açıklamadır):
      * 'Text (with aya numbers)': her satır 'sure|ayet|metin'
      * 'Text' (numarasız): her satır bir ayet, mushaf sırasıyla; tam 6236 satır olmalı
    Metin olduğu gibi kullanılır (lisans gereği değiştirilmez). Biçim tanınmazsa ValueError.
    """
    yol = yol or tanzil_yolu()
    if not yol.exists():
        return None
    with open(yol, encoding="utf-8-sig") as f:
        satirlar = [s.strip() for s in f if s.strip() and not s.lstrip().startswith("#")]

    metin: dict[tuple[int, int], str] = {}
    if any("|" in s for s in satirlar):
        for satir in satirlar:
            parcalar = satir.split("|", 2)
            if len(parcalar) != 3:
                continue
            try:
                metin[(int(parcalar[0]), int(parcalar[1]))] = parcalar[2]
            except ValueError:
                continue
    elif len(satirlar) == sum(AYET_SAYILARI):
        i = 0
        for sure, sayi in enumerate(AYET_SAYILARI, start=1):
            for ayet in range(1, sayi + 1):
                metin[(sure, ayet)] = satirlar[i]
                i += 1

    if len(metin) != sum(AYET_SAYILARI):
        raise ValueError(
            f"Tanzil dosyasının biçimi tanınmadı ({goreli(yol)}): {len(metin)} ayet okundu, "
            f"{sum(AYET_SAYILARI)} bekleniyordu. tanzil.net/download'dan Uthmani metni "
            "'Text (with aya numbers)' biçiminde yeniden indirin."
        )
    return metin
