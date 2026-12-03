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

def tanzil_yolu() -> Path:
    """Varsayılan: <depo>/veri/tanzil/quran-uthmani.txt
    Sunucuda ham veri depo dışında duruyorsa NIZAM_VERI ortam değişkeniyle gösterin,
    ör. NIZAM_VERI=D:\\nizam\\veri
    """
    veri = Path(os.environ.get("NIZAM_VERI", KOK / "veri"))
    return veri / "tanzil" / "quran-uthmani.txt"


def tanzil_yukle(yol: Path | None = None) -> dict[tuple[int, int], str] | None:
    """Tanzil 'Text (with aya numbers)' biçimi: her satır 'sure|ayet|metin'. '#' ile başlayan satırlar açıklamadır."""
    yol = yol or tanzil_yolu()
    if not yol.exists():
        return None
    metin: dict[tuple[int, int], str] = {}
    with open(yol, encoding="utf-8-sig") as f:
        for satir in f:
            satir = satir.strip()
            if not satir or satir.startswith("#"):
                continue
            parcalar = satir.split("|", 2)
            if len(parcalar) != 3:
                continue
            try:
                metin[(int(parcalar[0]), int(parcalar[1]))] = parcalar[2]
            except ValueError:
                continue
    return metin
