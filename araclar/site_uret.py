#!/usr/bin/env python3
"""Web sitesini üretir (K-028): ciktilar/ altında

    index.html        ana sayfa: proje, sayılar, bütün bölümlere bağlantılar
    manevi.html      Kur'an, hadis ve Risale kartları (ayetler Arapça ve Diyanet mealiyle, vurgular aynı renkte)
    maddi/            her bilimsel yasa için ayrı sayfa (canlı görsel, denklem, çalışma prensibi...) ve
                      solda alanlara göre ağaç; görseller gorseller/canli/<kart>.js → canli/ (K-030)
    harita.html       ilişki haritası: kartlar, kavramlar, bağlantılar ve keşif adayları
    adaylar.html      keşif adayları (+ adaylar.csv)
    olgular.html      olgular: ayet, hadis ve Risale'nin vurguladığı maddi olgular, kaynaklarıyla (K-049)
    durum.html        ilerleme: kart ve bağlantı sayıları, tekrar eden doğrulama işleri, hakem bekleyen
                      bağlantılar, görseli ya da kavramı eksik kartlar (K-037)
    veritabani.html   veritabanı: indirme, korpuslar ve lisansları, tablolar, örnek sorgular
    site.css          ortak stil

Slaytlar siteye konmaz; gerekince yerelde slayt_uret.py + Quarto ile üretilir (K-030). Veri ciktilar/nizam.db'den okunur; önce
python araclar/vt_derle.py çalıştırılmalı. GitHub her birleştirmede siteyi derleyip yayınlar:
https://mfatihtalu.github.io/sanattaki-intizam/

Kullanım:
    python araclar/site_uret.py              # ciktilar/nizam.db → ciktilar/*.html
    python araclar/site_uret.py --vt baska.db --cikti baska/klasor
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import os
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

import ortak
from slayt_uret import ETIKET

# GitHub'da derlenirken deponun güncel adı ortamdan gelir (depo yeniden adlandırılırsa bağlantılar bozulmasın)
DEPO = "https://github.com/" + os.environ.get("GITHUB_REPOSITORY", "mfatihtalu/sanattaki-intizam")
DOSYA_URL = DEPO + "/blob/main/"
SAYFALAR = [("index.html", "Ana sayfa"), ("esma.html", "Esmâ"), ("maksad.html", "Maksatlar"), ("manevi.html", "Manevi"), ("maddi/index.html", "Maddi"),
            ("harita.html", "İlişki haritası"), ("durum.html", "Durum"),
            ("veritabani.html", "Veritabanı")]
ROL_ADI = {"dayanak": "dayanak", "ornek": "örnek"}   # olgunun hakikatteki rolü (K-051)
TUR_ADI = {"ayet": "Kur'an", "hadis": "Hadisler", "risale": "Risale-i Nur", "yasa": "Bilim", "kavram": "Kavram", "olgu": "Olgu", "esma": "Esmâ", "maksad": "Maksat"}
TUR_SIRASI = ("ayet", "hadis", "risale", "yasa")
KATALOG_TURLERI = ("ayet", "hadis", "risale")   # bilimsel yasaların kendi bölümü var (maddi/)
DURUM_ADI = {"taslak": "taslak", "incelemede": "incelemede", "onayli": "onaylı"}
ADAY_DURUM = {"bekliyor": "İnceleme bekliyor", "kabul": "Kabul edildi (bağlantı oldu)",
              "bagli": "Kartlar zaten bağlı", "reddedildi": "Reddedildi", "ertelendi": "Ertelendi"}
KURAN_ADI = {"kaynak_metin": "kaynak metin", "klasik_tefsir": "klasik tefsir", "ekip_yorumu": "ekip yorumu"}
RENK_SAYISI = 8
e = html.escape


# --- Veri ---------------------------------------------------------------------

class Veri:
    def __init__(self, yol: Path):
        db = sqlite3.connect(yol)
        db.row_factory = sqlite3.Row
        q = lambda s, *a: db.execute(s, a).fetchall()  # noqa: E731
        self.meta = {r["anahtar"]: r["deger"] for r in q("SELECT * FROM meta")}
        self.dugum = {r["id"]: dict(r) | {"v": json.loads(r["veri"])} for r in q("SELECT * FROM dugum")}
        self.kenar = [dict(r) for r in q("SELECT * FROM kenar ORDER BY id")]
        self.turler = {r["ad"]: dict(r) for r in q("SELECT * FROM baglanti_turu")}
        self.kavram_bag = [dict(r) for r in q("SELECT * FROM dugum_kavram")]
        self.olgu_bag = [dict(r) for r in q("SELECT * FROM dugum_olgu")]
        self.olgu_yer = [dict(r) for r in q("SELECT * FROM olgu_yer ORDER BY rowid")]   # kartsız yerler (K-051)
        self.esma_atif = [dict(r) for r in q("SELECT * FROM esma_atif ORDER BY rowid")]   # Esmâ (K-053)
        self.esma_fen = [dict(r) for r in q("SELECT * FROM esma_fen ORDER BY rowid")]
        self.fen_alan = [dict(r) for r in q("SELECT * FROM fen_alan ORDER BY rowid")]   # K-061
        self.esma_cevsen = [dict(r) for r in q("SELECT * FROM esma_cevsen ORDER BY rowid")]   # Cevşen (K-054)
        self.esma_hakikat = [dict(r) for r in q("SELECT * FROM esma_hakikat ORDER BY rowid")]   # hakikat ve temsil (K-065)
        self.maksad_atif = [dict(r) for r in q("SELECT * FROM maksad_atif ORDER BY rowid")]   # manevi çekirdekler (K-067)
        self.aday = [dict(r) | {"kanit_v": json.loads(r["kanit"] or "{}"), "turler_v": json.loads(r["olasi_turler"] or "[]")}
                     for r in q("SELECT * FROM aday ORDER BY durum != 'bekliyor', skor DESC, kimlik")]
        self.basari = [dict(r) for r in q("SELECT * FROM yontem_basarisi ORDER BY yontem")]
        self.korpus = [dict(r) for r in q("SELECT * FROM korpus ORDER BY ad")]
        self.kuran = {(r["sure"], r["ayet"]): r["metin"] for r in q(
            "SELECT sure, ayet, metin FROM ayet WHERE korpus = 'quran-ai-onbellek'")}
        self.meal = {(r["sure"], r["ayet"]): r["metin"] for r in q(
            "SELECT sure, ayet, metin FROM meal WHERE korpus = 'quran-ai-diyanet'")}
        self.capraz = [dict(r) for r in q(
            "SELECT tur, korpus_a, korpus_b, COUNT(*) n, SUM(esit) esit, AVG(benzerlik) ort FROM capraz_denetim "
            "GROUP BY tur, korpus_a, korpus_b")]
        self.tablolar = [(r["name"], db.execute(f'SELECT COUNT(*) FROM "{r["name"]}"').fetchone()[0])
                         for r in q("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE '%_ara%' "
                                    "AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        self.gorunumler = [r["name"] for r in q("SELECT name FROM sqlite_master WHERE type = 'view' ORDER BY name")]
        self.boyut = yol.stat().st_size
        db.close()

    def kartlar(self, tur: str | None = None) -> list[dict]:
        return [d for d in self.dugum.values() if d["tur"] not in ("kavram", "olgu", "esma", "maksad") and (tur is None or d["tur"] == tur)]

    def esmalar(self) -> list[dict]:
        return [d for d in self.dugum.values() if d["tur"] == "esma"]

    def maksadlar(self) -> list[dict]:
        return [d for d in self.dugum.values() if d["tur"] == "maksad"]

    def olgular(self) -> list[dict]:
        return [d for d in self.dugum.values() if d["tur"] == "olgu"]

    def ad(self, kid: str) -> str:
        d = self.dugum.get(kid)
        return (d["ad_tr"] if d else None) or kid


# --- Ortak sayfa iskeleti -------------------------------------------------------

def kart_adresi(veri: "Veri", kid: str, kok: str = "") -> str:
    """Kartın sitedeki sayfası: yasa → maddi/<ad>.html, diğerleri → manevi.html#<id>."""
    d = veri.dugum.get(kid)
    if d and d["tur"] == "yasa":
        return f"{kok}maddi/{bilim_dosyasi(d)}"
    return f"{kok}manevi.html#{kid}"


def bilim_dosyasi(d: dict) -> str:
    return Path(d["dosya"]).stem + ".html"


def sayfa(veri: Veri, dosya: str, baslik: str, govde: str, bas_ek: str = "", son_ek: str = "", kok: str = "") -> str:
    aktif = ' class="aktif"'
    bolum = dosya.split("/")[0] + "/" if "/" in dosya else dosya
    nav = "".join(f'<a href="{kok}{d}"{aktif if d == dosya or (d.startswith(bolum) and "/" in d) else ""}>{e(a)}</a>'
                  for d, a in SAYFALAR)
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)} · Sanattaki İntizam</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/amiri@5/400.css">
<link rel="stylesheet" href="{kok}site.css">{bas_ek}
</head><body>
<header class="ust"><nav>{nav}
<a href="{DEPO}" class="dis">GitHub ↗</a></nav></header>
<main>{govde}</main>
<footer>quran.ai ve <a href="https://tanzil.net">Tanzil Project</a> · Meal: Diyanet İşleri Başkanlığı
· Risale-i Nur: e-Risale · Hadis: sunnah.com · <b>Kartlar taslaktır; hakem incelemesinden geçmemiştir.</b></footer>
{son_ek}</body></html>
"""


CSS = """
:root { --zemin:#fbf8f1; --kagit:#fffdf8; --cizgi:#e5dcc8; --metin:#25221c; --soluk:#6b7280; --vurgu:#6b5d3f;
  --ayet:#24804f; --hadis:#0f766e; --risale:#6d28d9; --yasa:#2563c9; --kavram:#8a8a8a; --olgu:#c27803; --esma:#9b1c47; --maksad:#1e3a5f; }
* { box-sizing: border-box; }
body { margin:0; background:var(--zemin); color:var(--metin); font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif; }
a { color:#1f5fbf; } a:hover { text-decoration:underline; }
header.ust { position:sticky; top:0; z-index:10; display:flex; flex-wrap:wrap; gap:.4rem 1.2rem; align-items:center;
  padding:.6rem 1.4rem; background:#f4eddc; border-bottom:1px solid var(--cizgi); }
header.ust nav { display:flex; flex-wrap:wrap; gap:.2rem .9rem; }
header.ust nav a { color:#3b3428; text-decoration:none; padding:.15rem 0; border-bottom:2px solid transparent; }
header.ust nav a.aktif { border-color:var(--vurgu); font-weight:600; }
header.ust nav a.dis { color:var(--soluk); }
main { max-width:1180px; margin:0 auto; padding:1.4rem 1.2rem 3rem; }
footer { max-width:1180px; margin:0 auto; padding:1rem 1.2rem 2rem; color:var(--soluk); font-size:.82rem; border-top:1px solid var(--cizgi); }
h1 { font-size:2rem; margin:.4rem 0 .2rem; color:#2b261d; } h2 { margin-top:2rem; color:#2b261d; }
.alt { color:var(--soluk); margin-top:0; font-size:1.05rem; }
.kutular { display:grid; grid-template-columns:repeat(auto-fill,minmax(250px,1fr)); gap:1rem; margin:1.2rem 0; }
.kutu { display:block; background:var(--kagit); border:1px solid var(--cizgi); border-radius:10px; padding:1rem 1.1rem;
  color:inherit; text-decoration:none; transition:box-shadow .15s; }
a.kutu:hover { box-shadow:0 3px 12px rgba(80,60,20,.12); text-decoration:none; }
.kutu h3 { margin:.1rem 0 .35rem; font-size:1.1rem; color:var(--vurgu); } .kutu p { margin:0; color:#4a4438; font-size:.93rem; }
.sayilar { display:grid; grid-template-columns:repeat(auto-fill,minmax(128px,1fr)); gap:.7rem; margin:1rem 0; }
.sayi { background:var(--kagit); border:1px solid var(--cizgi); border-radius:10px; padding:.7rem .9rem; }
a.sayi, a.sayi:hover { display:block; color:inherit; text-decoration:none; } a.sayi:hover { box-shadow:0 3px 12px rgba(80,60,20,.12); }
a.sayi b { color:var(--vurgu); }
.cerceve-giris { font-size:1.08rem; margin:.4rem 0 .9rem; }
.kopru { display:grid; grid-template-columns:minmax(0,3fr) auto minmax(0,1.25fr) auto minmax(0,1.25fr); gap:.5rem;
  align-items:stretch; margin:1.2rem 0 1.4rem; }
.kanat { border:1px solid var(--cizgi); border-top:4px solid; border-radius:10px; padding:.7rem .9rem .5rem; background:#fffdf8; }
.kanat h2 { margin:0 0 .2rem; font-size:1rem; letter-spacing:.04em; text-transform:uppercase; }
.kanat .sayilar { margin:.5rem 0; grid-template-columns:repeat(auto-fill,minmax(110px,1fr)); }
.k-manevi { border-top-color:var(--ayet); } .k-manevi h2 { color:var(--ayet); }
.k-kopru { border-top-color:var(--olgu); background:#fff8ec; } .k-kopru h2 { color:var(--olgu); }
.k-maddi { border-top-color:var(--yasa); } .k-maddi h2 { color:var(--yasa); }
.k-esma { border-top-color:var(--esma); background:#fdf6f8; margin:1rem 0 .2rem; } .k-esma h2 { color:var(--esma); }
.k-esma .sayilar { grid-template-columns:repeat(auto-fill,minmax(150px,1fr)); }
.ust-katman { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:.6rem; margin:1rem 0 .2rem; }
.ust-katman .k-esma { margin:0; }
.k-maksad { border-top-color:var(--maksad); background:#f4f7fb; } .k-maksad h2 { color:var(--maksad); }
.k-maksad .sayilar { grid-template-columns:repeat(auto-fill,minmax(150px,1fr)); }
p.maksadlar { margin:.2rem 0 .6rem; } p.maksadlar .k-baslik { display:inline; margin-right:.4rem; }
a.maksad { display:inline-block; color:var(--maksad); border:1px solid #b8c6d8; background:#f4f7fb; border-radius:999px;
  padding:0 .55rem; margin:0 .25rem .2rem 0; font-size:.85rem; text-decoration:none; }
.kart.t-maksad { border-left-color:var(--maksad); } .kart.t-maksad.alt-kat { margin-left:1.6rem; }
@media (max-width: 700px) { .ust-katman { grid-template-columns:1fr; } }
.esma-ok { text-align:center; font-size:1.6rem; color:var(--esma); line-height:1; margin:.1rem 0 -.6rem; }
.isimler a, a.isim { color:var(--esma); } .kart.t-esma { border-left-color:var(--esma); }
.kart.t-esma ul.kaynak { margin:.3rem 0 .2rem; padding-left:1.2rem; } .kart.t-esma ul.kaynak li { margin:.12rem 0; }
.ar-kisa { font-family:"Amiri","Scheherazade New","Traditional Arabic",serif; font-size:1.2rem; direction:rtl; unicode-bidi:isolate; }
.cevsen { color:var(--esma); }
.kopru .ok { align-self:center; font-size:1.8rem; color:var(--olgu); }
.cizge-sayilar h2 { font-size:1rem; letter-spacing:.04em; text-transform:uppercase; color:var(--soluk); margin:0; }
@media (max-width: 820px) { .kopru { grid-template-columns:minmax(0,1fr); } .kopru .ok { justify-self:center; transform:rotate(90deg); line-height:1; } }
.sayi b { display:block; font-size:1.7rem; line-height:1.1; } .sayi span { color:var(--soluk); font-size:.85rem; }
.olgular a { color:var(--olgu); }
.kart.t-olgu { border-left-color:var(--olgu); }
.kart.t-olgu ul.kaynak { margin:.3rem 0 .2rem; padding-left:1.2rem; } .kart.t-olgu ul.kaynak li { margin:.12rem 0; }
.suzgec { position:sticky; top:52px; z-index:5; display:flex; flex-wrap:wrap; gap:.5rem; align-items:center; padding:.6rem 0; background:var(--zemin); }
.suzgec input { flex:1 1 240px; padding:.45rem .7rem; border:1px solid var(--cizgi); border-radius:6px; font:inherit; background:#fff; }
.suzgec button { padding:.35rem .8rem; border:1px solid var(--cizgi); border-radius:999px; background:#fff; cursor:pointer; font:inherit; font-size:.9rem; }
.suzgec button.secili { background:var(--vurgu); color:#fff; border-color:var(--vurgu); }
.kart { background:var(--kagit); border:1px solid var(--cizgi); border-left:5px solid var(--kavram); border-radius:8px;
  padding:1rem 1.2rem; margin:1rem 0; scroll-margin-top:110px; }
.kart.t-ayet { border-left-color:var(--ayet); } .kart.t-hadis { border-left-color:var(--hadis); }
.kart.t-risale { border-left-color:var(--risale); } .kart.t-yasa { border-left-color:var(--yasa); }
.kopru3 { display:grid; grid-template-columns:1fr 1.35fr 1fr; gap:.6rem; margin:.6rem 0; }
.kopru3.h-t { grid-template-columns:1fr 1.35fr; } .kopru3.h-o { grid-template-columns:1fr 1fr; } .kopru3.h { grid-template-columns:1fr; }
@media (max-width:820px) { .kopru3, .kopru3.h-t, .kopru3.h-o { grid-template-columns:1fr; } }
.kopru3 > div { background:#fff; border:1px solid var(--cizgi); border-radius:8px; padding:.55rem .75rem; font-size:.94rem; }
.kopru3 .k-hakikat { border-top:4px solid var(--esma); } .kopru3 .k-temsil { border-top:4px solid var(--risale); }
.kopru3 .k-olgu { border-top:4px solid var(--olgu); }
.kopru3 p.anahtar { margin:0 0 .4rem; font-style:italic; } a.metne { text-decoration:none; font-style:normal; font-weight:600; }
.vech-oz { font-weight:400; color:#4a4438; }
.k-baslik { font-size:.72rem; text-transform:uppercase; letter-spacing:.06em; color:var(--soluk); font-weight:600; margin-bottom:.35rem; }
.kopru3 blockquote { margin:0 0 .4rem; padding:0; border:0; background:none; font-style:normal; }
.kopru3 ul, .kopru3 ol { margin:0; padding-left:1.1rem; } .kopru3 ol.parcalar { margin:.1rem 0 .4rem; font-size:.88rem; color:#4a4438; } .kopru3 li { margin:.25rem 0; }
.isimler { margin:.3rem 0 0; } a.isim { display:inline-block; font-size:.8rem; padding:.02rem .5rem; margin:.1rem .25rem .1rem 0;
  border-radius:999px; background:#f7e8ee; color:var(--esma); text-decoration:none; }
.temsil { padding:.35rem 0; border-bottom:1px dashed var(--cizgi); } .temsil:last-child { border-bottom:0; }
.temsil .t-ad { font-weight:600; } .temsil p { margin:.25rem 0; }
.temsil .t-cozum { padding-left:.6rem; border-left:3px solid var(--esma); }
.temsil.t-fiziksel .rozet { background:#fdf0d8; color:#8a5a00; }
ul.esleme { list-style:none; padding:0 !important; margin:.3rem 0 0 !important; font-size:.88rem; }
ul.esleme .ok { color:var(--soluk); }
.rol { font-size:.72rem; padding:0 .4rem; border-radius:999px; background:#eef2f7; color:#475569; }
.rol.r-dayanak { background:#e7f3ec; color:#1f6b45; }
details.vech-kopru { margin:.35rem 0; } details.vech-kopru > summary { cursor:pointer; font-weight:600; color:#3b3428; padding:.3rem .5rem;
  border:1px solid var(--cizgi); border-radius:6px; background:#faf7ef; }
details.kisim { margin:.35rem 0; } details.kisim > summary { cursor:pointer; font-weight:600; color:#3b3428; padding:.45rem .7rem;
  background:var(--kagit); border:1px solid var(--cizgi); border-left:5px solid var(--risale); border-radius:8px; }
details.kisim > summary span { color:var(--soluk); font-weight:400; font-size:.85rem; margin-left:.3rem; }
details.kisim[open] > summary { margin-bottom:.2rem; } details.kisim > .kart { margin-left:1rem; }
.kart h3 { margin:0 0 .2rem; font-size:1.15rem; } .kart .kunye { color:var(--soluk); font-size:.85rem; margin-bottom:.5rem; }
.rozet { display:inline-block; font-size:.75rem; padding:.05rem .5rem; border-radius:999px; background:#efe7d4; color:#5b4f36; margin-right:.3rem; }
.arapca { font-family:"Amiri","Scheherazade New","Traditional Arabic",serif; font-size:1.65rem; line-height:2.1; direction:rtl; text-align:right; margin:.3rem 0 .6rem; }
.meal { font-size:1.05rem; margin:.2rem 0 .6rem; }
.oz { color:#3d382e; } .soluk { color:var(--soluk); font-size:.88rem; }
.v { font-weight:700; }
.v1{color:#c0392b}.v2{color:#1f6fd1}.v3{color:#1e8449}.v4{color:#b9770e}.v5{color:#7d3c98}.v6{color:#117a8b}.v7{color:#c2185b}.v8{color:#8a8a00}
.etiketler span { display:inline-block; font-size:.78rem; padding:.05rem .45rem; margin:.15rem .2rem 0 0; border:1px solid var(--cizgi); border-radius:4px; color:#5b5345; }
.baglar { margin:.5rem 0 0; padding-left:1.1rem; font-size:.9rem; }
blockquote { margin:.5rem 0; padding:.4rem .9rem; border-left:3px solid var(--risale); background:#f7f3fd; }
table { border-collapse:collapse; width:100%; margin:.6rem 0 1.4rem; font-size:.9rem; background:var(--kagit); }
th,td { border-bottom:1px solid var(--cizgi); padding:.4rem .55rem; text-align:left; vertical-align:top; }
th { background:#f4eddc; } code { font-size:.82rem; word-break:break-all; }
pre { background:#2b2a27; color:#f1ede4; padding:.8rem 1rem; border-radius:6px; overflow:auto; font-size:.85rem; }
.uyari { background:#fff7e0; border-left:4px solid #d9a400; padding:.6rem 1rem; border-radius:4px; }
#harita { height:72vh; background:#fff; border:1px solid var(--cizgi); border-radius:8px; }
.lejant span { display:inline-flex; align-items:center; gap:.3rem; margin-right:1rem; font-size:.88rem; }
.lejant i { display:inline-block; width:12px; height:12px; border-radius:50%; }
.denklem { font-size:1.15rem; margin:.4rem 0; overflow-x:auto; }
/* Maddi: sol ağaç + yasa sayfası (K-030, K-031) */
.bilim { display:grid; grid-template-columns:250px minmax(0,1fr); gap:1.6rem; align-items:start; }
.agac { position:sticky; top:64px; max-height:calc(100vh - 80px); overflow:auto; background:var(--kagit);
  border:1px solid var(--cizgi); border-radius:10px; padding:.8rem .7rem; font-size:.93rem; }
.agac input { width:100%; padding:.4rem .55rem; border:1px solid var(--cizgi); border-radius:6px; font:inherit; font-size:.9rem; margin-bottom:.4rem; }
.agac details { margin:.25rem 0; } .agac summary { cursor:pointer; font-weight:600; color:#3b3428; padding:.2rem .2rem; }
.agac summary span { color:var(--soluk); font-weight:400; font-size:.8rem; }
.agac ul { list-style:none; margin:.15rem 0 .3rem; padding:0 0 0 .9rem; border-left:1px solid var(--cizgi); }
.agac li a { display:block; padding:.22rem .5rem; border-radius:5px; color:#2b261d; text-decoration:none; }
.agac li a:hover { background:#f4eddc; } .agac li a.aktif { background:var(--yasa); color:#fff; }
.yasa h1 { margin-top:0; } .yasa h2 { font-size:1.2rem; margin-top:1.6rem; color:var(--yasa); }
.yasa .kunye { margin:.2rem 0 1rem; }
.canli-bolum { background:#fff; border:1px solid var(--cizgi); border-radius:12px; padding:.9rem 1rem 1rem; margin:1rem 0 1.2rem; }
.canli-bolum.bos { color:var(--soluk); text-align:center; padding:2rem 1rem; }
.canli-tuval { display:block; max-width:100%; }
.canli-denetim { display:flex; flex-wrap:wrap; gap:.6rem 1.2rem; align-items:center; margin:.6rem 0 .3rem; }
.canli-kaydirici { display:flex; align-items:center; gap:.5rem; font-size:.92rem; }
.canli-kaydirici input { width:170px; accent-color:var(--yasa); } .canli-kaydirici output { min-width:4.5rem; font-weight:600; }
.canli-denetim button { padding:.38rem .8rem; border:1px solid var(--cizgi); border-radius:999px; background:#fff; cursor:pointer; font:inherit; font-size:.9rem; }
.canli-denetim button.canli-oynat { background:var(--yasa); color:#fff; border-color:var(--yasa); }
.canli-kutucuk { font-size:.92rem; }
.canli-okuma { font-size:.95rem; margin:.3rem 0; } .canli-not { color:var(--soluk); font-size:.82rem; margin:.4rem 0 0; }
.vech { background:#f1ecfd; border-radius:3px; padding:0 .12em; }
.vech sup { color:var(--risale); font-weight:700; margin-right:.15em; }
.vech:target { background:#e2d6fb; outline:2px solid var(--risale); }
.oz .ref { color:var(--soluk); font-size:.88em; }
.vech-dis { margin:.2rem 0 .6rem; padding-left:1.6rem; } .vech-dis li { margin:.15rem 0; }
.vech-dis li.vech { background:none; } .vech-dis li::marker { color:var(--risale); font-weight:700; }
.derleme-vech { border-top:1px solid #e6e6e6; margin-top:.7rem; padding-top:.3rem; }
.derleme-vech h4 { margin:.3rem 0 .4rem; font-size:1rem; color:var(--ayet); }
.vech-liste { font-size:.9rem; color:var(--soluk); } .vech-liste a { color:var(--risale); text-decoration:none; }
.mana { background:#edf7f1; border-left:4px solid #24804f; padding:.6rem .9rem; border-radius:4px; margin:1.4rem 0 .6rem; }
.mana p { margin:.3rem 0 0; }
.sayfa-gez { display:flex; justify-content:space-between; gap:1rem; margin-top:2rem; padding-top:1rem; border-top:1px solid var(--cizgi); }
.durum-tablo td.n { text-align:right; font-variant-numeric:tabular-nums; } .durum-tablo td.sifir { color:var(--soluk); }
details.liste { margin:.3rem 0; } details.liste summary { cursor:pointer; white-space:nowrap; } details.liste ul { margin:.3rem 0 .6rem; }
@media (max-width: 820px) { .bilim { grid-template-columns:minmax(0,1fr); } .agac { position:static; max-height:none; order:2; }
  table.durum-tablo { display:block; overflow-x:auto; } }
@media (max-width: 480px) { .canli-kaydirici input { width:120px; } }
"""


# --- Ayet: Arapça ve meal, vurgular aynı renkte ----------------------------------

def arapca_html(v: dict, kuran: dict) -> str:
    s, ay = v["sure"]["numara"], v["ayetler"]
    renk = ortak.arapca_renkleri(v.get("vurgu"))
    parcalar = []
    for a in range(ay["baslangic"], ay["bitis"] + 1):
        metin = kuran.get((s, a))
        if not metin:
            return '<p class="soluk">Arapça metin önbellekte yok.</p>'
        kelimeler = ortak.arapca_kelimeler(metin)
        renkler = [renk.get((s, a, n)) if n else None for _, n in kelimeler]
        for i, (_, n) in enumerate(kelimeler):  # iki yanı aynı renkteki durak işareti o renge katılır
            if n is None and 0 < i < len(kelimeler) - 1 and renkler[i - 1] is not None and renkler[i - 1] == renkler[i + 1]:
                renkler[i] = renkler[i - 1]
        gruplar: list[list] = []
        for (p, _), r in zip(kelimeler, renkler):
            if gruplar and gruplar[-1][0] == r:
                gruplar[-1][1].append(p)
            else:
                gruplar.append([r, [p]])
        parcalar.append(" ".join(
            f'<span class="v v{r % RENK_SAYISI + 1}">{e(" ".join(p))}</span>' if r is not None else e(" ".join(p))
            for r, p in gruplar) + f" ({str(a).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))})")
    return f'<div class="arapca" lang="ar">{" ".join(parcalar)}</div>'


def meal_html(metin: str, vurgu) -> str:
    ifadeler = [" ".join(x["meal"].split()) for x in ortak.vurgu_ogeleri(vurgu)]
    konumlar, _ = ortak.vurgu_konumlari(metin, ifadeler)
    parca, onceki = [], 0
    for bas, son, i in konumlar:
        if bas < onceki:
            continue
        parca += [e(metin[onceki:bas]), f'<span class="v v{i % RENK_SAYISI + 1}">{e(metin[bas:son])}</span>']
        onceki = son
    parca.append(e(metin[onceki:]))
    return "".join(parca)


def ayet_etiketi(v: dict) -> str:
    if ortak.derleme_mi(v):
        return ", ".join(ayet_etiketi(y) for y in ortak.ayet_parcalari(v))
    ay = v["ayetler"]
    aralik = str(ay["baslangic"]) if ay["baslangic"] == ay["bitis"] else f"{ay['baslangic']}-{ay['bitis']}"
    return f"{v['sure']['ad']} {v['sure']['numara']}:{aralik}"


def ayet_grubu(v: dict) -> str:
    konu = set(v.get("konu") or [])
    for g, ad in (("kasem", "Üzerine yemin edilenler"), ("tefekkür", "Hiç düşünmezler mi?"),
                  ("akıl", "Hiç akletmezler mi?"), ("nazar", "Hiç bakmazlar mı?")):
        if g in konu:
            return ad
    return "RisoNur"   # Risale-i Nur'un tefsir ettiği ayetler


# --- Katalog -----------------------------------------------------------------------

def kart_bagları(veri: Veri, kid: str) -> str:
    satirlar = []
    for k in veri.kenar:
        if kid not in (k["kaynak"], k["hedef"]):
            continue
        diger = k["hedef"] if k["kaynak"] == kid else k["kaynak"]
        yon = "→" if k["kaynak"] == kid else "←"
        satirlar.append(f'<li>{yon} <b>{e(k["tur"])}</b> <a href="{e(kart_adresi(veri, diger))}">{e(veri.ad(diger))}</a> '
                        f'<span class="soluk">({e(KURAN_ADI.get(k["kuran"], k["kuran"]))}, güven: {e(k["guven"] or "-")}, '
                        f'{"hakem onaylı" if k["onayli"] else "hakem bekliyor"})</span></li>')
    return f'<ul class="baglar">{"".join(satirlar)}</ul>' if satirlar else ""


def kart_sirasi(veri: Veri, dugum: str) -> tuple:
    """Kart listelerinde sıra: Risale kartları Külliyat sırasıyla, ötekiler kimlikle."""
    d = veri.dugum[dugum]
    return ortak.risale_kart_sirasi(d["v"]) if d["tur"] == "risale" else ((), dugum)


def ilgili_risale_kartlari(veri: "Veri", v: dict) -> list[dict]:
    """Ayet kartının tefsir notlarındaki cümle aralıklarıyla örtüşen yerleri olan Risale kartları (K-070)."""
    notlar = [n["metin_id"] for n in v.get("tefsir_notlari") or [] if isinstance(n.get("metin_id"), str)]
    return [r for r in veri.kartlar("risale")
            if any(ortak.araliklar_ortusur(a, b) for a in notlar for b in ortak.risale_metin_idleri(r["v"]))]


def kart_html(veri: Veri, d: dict) -> str:
    v, kid, tur = d["v"], d["id"], d["tur"]
    kavramlar = sorted({b["kavram"] for b in veri.kavram_bag if b["dugum"] == kid})
    etiket = "".join(f"<span>{e(veri.ad(k))}</span>" for k in kavramlar)
    govde = []
    if tur == "ayet" and ortak.derleme_mi(v):
        govde.append(f'<p class="oz soluk">{e(v["oz"]["tr"])}</p>')
        govde.append(derleme_html(veri, kid, v))
    elif tur == "ayet":
        govde.append(arapca_html(v, veri.kuran))
        meal = ortak.kart_meali(v, veri.meal)
        if meal:
            govde.append(f'<p class="meal">{meal_html(meal, v.get("vurgu"))} <span class="soluk">({e(ayet_etiketi(v))})</span></p>')
        govde.append(f'<p class="oz soluk">{e(v["oz"]["tr"])}</p>')
        # Risale tefsir notları (K-044)
        for n in v.get("tefsir_notlari") or []:
            if n.get("not"):
                govde.append(f'<p><b>Risale:</b> {e(" ".join(n["not"].split()))}</p>')
        # Ayetin anlatıldığı yeri taşıyan Risale kartları (K-070): tefsir notunun cümle aralığıyla örtüşen yerler;
        # ayetin olguları o kartlardadır. Saklanan bir bağlantı değil, cümle kimliklerinden her derlemede çıkarılır.
        ilgili = ilgili_risale_kartlari(veri, v)
        if ilgili:
            govde.append('<p class="soluk"><b>Risale kartı:</b> ' + ", ".join(
                f'<a href="{e(kart_adresi(veri, r["id"]))}">{e(r["v"]["ad"]["tr"])}</a>' for r in ilgili) + "</p>")
    elif tur == "yasa":
        govde.append(f'<p class="oz">{e(v["oz"]["tr"])}</p>')
        if (v.get("denklem") or {}).get("latex"):
            govde.append(f'<div class="denklem">\\[{e(v["denklem"]["latex"])}\\]</div>')
        if v.get("kullanim"):
            govde.append("<p><b>Kullanım:</b> " + ", ".join(e(str(x)) for x in v["kullanim"]) + "</p>")
        if v.get("gecerlilik"):
            govde.append(f'<p class="soluk"><b>Sınır:</b> {e(" ".join(str(v["gecerlilik"]).split()))}</p>')
    elif tur == "risale":   # köprü düzeni (K-065)
        govde.append(f'<p class="oz">{e(v["oz"]["tr"])}</p>')
        govde.append(maksad_html(veri, v))
        govde.append(risale_kopru_html(veri, kid, v))
        if v.get("yerler"):
            govde.append('<p class="soluk"><b>Öteki yerleri:</b> ' + e(ortak.yer_ozeti([y["bolum"] for y in v["yerler"]])) + "</p>")
        atif = ", ".join(f'{a["sure"]}:{a["ayet"]}' for a in v.get("kuran_atiflari") or [])
        if atif:
            govde.append(f'<p class="soluk">Andığı ayetler: {e(atif)}</p>')
    elif tur == "hadis":
        # Hadis metni yazılmaz (K-024, K-046): öz, Risale'deki yeri, e-Risale dipnotundaki kaynak, varsa sunnah.com
        ry = v.get("risale_yeri") or {}
        yer = " › ".join(x for x in (ry.get("eser"), ry.get("bolum")) if x)
        govde.append(f'<p class="oz">{e(v["oz"]["tr"])}' + (f' <span class="ref">— {e(yer)}</span>' if yer else "") + "</p>")
        govde.append(vecheler_html(kid, v.get("vecheler")))
        if v.get("risale_kaynagi"):
            govde.append(f'<p class="soluk"><b>Kaynak (e-Risale dipnotu):</b> {e(v["risale_kaynagi"])}</p>')
        if v.get("sunnah"):
            govde.append(f'<p class="soluk">sunnah.com: {e(v["sunnah"])}</p>')
        atif = ", ".join(f'{a["sure"]}:{a["ayet"]}' for a in v.get("kuran_atiflari") or [])
        if atif:
            govde.append(f'<p class="soluk">Andığı ayetler: {e(atif)}</p>')
    olgu_idler = list(dict.fromkeys(b["olgu"] for b in veri.olgu_bag if b["dugum"] == kid))
    if olgu_idler and tur != "risale":   # Risale kartında olgular sağ sütunda (K-065)   # maddi olgular: hakikat ile yasa arasındaki köprü (K-049); özellik ipucunda (K-051)
        ozellik = {}
        for b in veri.olgu_bag:
            if b["dugum"] == kid and b["ozellik"]:
                ozellik.setdefault(b["olgu"], b["ozellik"])
        govde.append('<p class="olgular"><b>Olgular:</b> ' + " · ".join(
            f'<a href="olgular.html#{e(o)}"' + (f' title="{e(ozellik[o])}"' if o in ozellik else "")
            + f'>{e(veri.ad(o))}</a>' for o in olgu_idler) + "</p>")
    durum = DURUM_ADI.get(d["durum"], d["durum"] or "")
    ara = " ".join([d["ad_tr"] or "", d["oz_tr"] or "", kid, ayet_etiketi(v) if tur == "ayet" else ""]
                   + [veri.ad(o) for o in olgu_idler]).lower()
    return (f'<article class="kart t-{tur}" id="{e(kid)}" data-tur="{tur}" data-ara="{e(ara)}">'
            f'<h3>{e(d["ad_tr"] or kid)}</h3>'
            f'<div class="kunye"><span class="rozet">{e(TUR_ADI[tur])}</span><span class="rozet">{e(durum)}</span>'
            f'{e(ayet_etiketi(v)) + " · " if tur == "ayet" else ""}<a href="{DOSYA_URL}{e(d["dosya"])}">kart dosyası</a></div>'
            + "".join(govde)
            + (f'<div class="etiketler">{etiket}</div>' if etiket else "")
            + kart_bagları(veri, kid) + "</article>")


TEMSIL_TURU = {"beseri": "beşerî", "fiziksel": "fiziksel"}
ROL_ADI = {"dayanak": "dayanak", "ornek": "örnek"}


def _isimler_html(veri: "Veri", esma) -> str:
    """Esmâ öğeleri: isim adları sözlüğe bağlantılı, birebir ifade ipucunda (K-053, K-065)."""
    parca = []
    for x in esma or []:
        for i in x.get("isimler") or []:
            parca.append(f'<a class="isim" href="esma.html#esma.{e(i)}" title="“{e(x.get("ifade") or x.get("meal") or "")}”">'
                         f'{e(veri.ad("esma." + i))}</a>')
    return "".join(dict.fromkeys(parca))


def maksad_html(veri: "Veri", v: dict) -> str:
    """Kartın dayandığı manevi çekirdekler (K-067): maksat adları sözlüğe bağlantılı, birebir ifade ipucunda."""
    if v.get("maksad_notu"):
        return f'<p class="maksadlar"><span class="k-baslik">Maksat</span> <span class="soluk">{e(v["maksad_notu"])}</span></p>'
    parca = [f'<a class="maksad" href="maksad.html#maksad.{e(m)}" title="“{e(x["ifade"])}”">{e(veri.ad("maksad." + m))}</a>'
             for x in v.get("maksad") or [] for m in x["maksadlar"]]
    return f'<p class="maksadlar"><span class="k-baslik">Maksat</span> {"".join(dict.fromkeys(parca))}</p>' if parca else ""


def risale_kopru_html(veri: "Veri", kid: str, v: dict) -> str:
    """Yeni yapıdaki Risale kartı (K-065) köprü düzeninde: Hakikat ve Esmâ (sol) ← Temsil (orta) → Olgu (sağ).
    Kartın kendi üçlüsü açık; veçheler (ör. Besmele'nin altı sırrı) kapalı gelir, tıklayınca aynı üçlüyle açılır."""
    def metne(metin_id, anahtar=None) -> str:
        """Metindeki yere bağlantı (K-071): e-Risale bölüm sayfası; anahtar söz varsa sayfada işaretli."""
        adres = ortak.erisale_adresi(metin_id, anahtar)
        return (f' <a class="metne" href="{e(adres)}" target="_blank" rel="noopener" title="Metinde oku (e-Risale): '
                f'{e(metin_id or "")}">↗</a>') if adres else ""

    def uclu(hakikat, temsiller, olgular, onek):
        parcalar = "".join(f"<li>{e(' '.join(p.split()))}</li>" for p in hakikat.get("parcalar") or [])
        if hakikat.get("metin"):
            ust = f'<blockquote>“{e(" ".join(hakikat["metin"].split()))}”</blockquote>'
        else:   # K-071: öz veçhe başlığında ya da kartın özünde; burada metnin kendi sözü ve metne bağlantı
            ust = (f'<p class="anahtar">“{e(" ".join(hakikat["anahtar"].split()))}”'
                   f'{metne(hakikat["metin_id"], hakikat["anahtar"])}</p>')
        sol = (ust + (f'<ol class="parcalar">{parcalar}</ol>' if parcalar else "")
               + (f'<p class="isimler">{_isimler_html(veri, hakikat.get("esma"))}</p>' if hakikat.get("esma") else ""))
        orta = []
        for t in temsiller:
            esleme = "".join(f'<li>{e(x["temsilde"])} <span class="ok">→</span> {e(x["hakikatte"])}</li>' for x in t.get("esleme") or [])
            orta.append(
                f'<div class="temsil t-{e(t["tur"])}" id="{e(onek)}--{e(t["id"])}"><div class="t-ad">{e(t["ad"])} '
                f'<span class="rozet">{e(TEMSIL_TURU.get(t["tur"], t["tur"]))}</span>'
                + ("" if t.get("metin") else metne(t["metin_id"])) + '</div>'
                + (f'<p class="t-metin">“{e(" ".join(t["metin"].split()))}”</p>' if t.get("metin") else "")
                + (f'<p class="t-cozum">“{e(" ".join(t["cozum"].split()))}”</p>' if t.get("cozum") else "")
                + (f'<ul class="esleme">{esleme}</ul>' if esleme else "")
                + (f'<p class="isimler">{_isimler_html(veri, t.get("esma"))}</p>' if t.get("esma") else "")
                + "</div>")
        sag = "".join(
            f'<li><a href="olgular.html#olgu.{e(x["olgu"])}">{e(veri.ad("olgu." + x["olgu"]))}</a> '
            f'<span class="rol r-{e(x.get("rol") or "")}">{e(ROL_ADI.get(x.get("rol"), x.get("rol") or ""))}</span>'
            + (f'<br><span class="soluk">{e(x["ozellik"])}</span>' if x.get("ozellik") else "")
            + (f' <span class="isimler">{_isimler_html(veri, x.get("esma"))}</span>' if x.get("esma") else "") + "</li>"
            for x in (ortak.esma_kalit(y, hakikat) for y in olgular))   # isim yazılmamışsa hakikatten (K-070)
        # Boş temsil ya da olgu sütunu çizilmez; kalan sütunlar genişler. Olgusu olmayan hakikatler Durum sayfasında.
        sinif = {(True, True): "", (True, False): " h-t", (False, True): " h-o", (False, False): " h"}[(bool(orta), bool(sag))]
        return (f'<div class="kopru3{sinif}">'
                f'<div class="k-hakikat"><div class="k-baslik">Hakikat · Esmâ</div>{sol}</div>'
                + (f'<div class="k-temsil"><div class="k-baslik">Temsil</div>{"".join(orta)}</div>' if orta else "")
                + (f'<div class="k-olgu"><div class="k-baslik">Olgu</div><ul>{sag}</ul></div>' if sag else "")
                + "</div>")
    parca = [uclu(v["hakikat"], v.get("temsiller") or [], v.get("olgular") or [], kid)]
    vecheler = [vc for vc in v.get("vecheler") or [] if "hakikat" in vc]
    if vecheler:
        parca.append(f'<p class="vech-liste"><b>Veçheler</b> <span class="soluk">({len(vecheler)}; tıklayınca açılır)</span></p>')
        for vc in vecheler:
            oz = vc["hakikat"].get("oz")   # K-071: veçhenin özü başlıkta; kapalı liste kartın özlü dökümü olur
            parca.append(f'<details class="vech-kopru" id="{e(kid)}--{e(vc["id"])}"><summary>{e(vc["ad"])}'
                         + (f' <span class="vech-oz">— {e(" ".join(oz.split()))}</span>' if oz else "") + "</summary>"
                         + uclu(vc["hakikat"], vc.get("temsiller") or [], vc.get("olgular") or [], f'{kid}--{vc["id"]}')
                         + "</details>")
    return "".join(parca)


def vecheler_html(kid: str, vecheler) -> str:
    """Hadis tema kartının veçheleri (K-038, K-047): ad, öz ve Risale'deki yerler kısaltılmış."""
    vech = []
    for n, x in enumerate(vecheler or [], 1):
        yerler = ortak.yer_ozeti([y["bolum"] for y in x["yerler"]])
        refs = list(dict.fromkeys(r for y in x["yerler"] for r in y.get("sunnah") or []))   # K-062
        sunnah = (' <span class="soluk">· sunnah.com: ' + ", ".join(
            f'<a href="https://sunnah.com/{e(r)}" rel="noopener">{e(r)}</a>' for r in refs) + "</span>") if refs else ""
        vech.append(f'<li class="vech" id="{e(kid)}--{e(x["id"])}" value="{n}"><b>{e(x["ad"])}:</b> '
                    f'{e(" ".join(x["oz"]["tr"].split()))} <span class="ref">— {e(yerler)}</span>{sunnah}</li>')
    return f'<p class="vech-liste"><b>Veçheler:</b></p><ol class="vech-dis">{"".join(vech)}</ol>' if vech else ""


def derleme_html(veri: "Veri", kid: str, v: dict) -> str:
    """Derleme ayet kartı (K-047, ör. Mucizeler): her veçhe başlığı, ayetleri (Arapça ve meal) ve Risale notu."""
    parca = []
    for x in v.get("vecheler") or []:
        ic = [f'<h4 id="{e(kid)}--{e(x["id"])}">{e(x["ad"])}</h4>']
        for y in x.get("ayet_yerleri") or []:
            ic.append(arapca_html(y, veri.kuran))
            meal = ortak.kart_meali(y, veri.meal)
            if meal:
                ic.append(f'<p class="meal">{meal_html(meal, y.get("vurgu"))} <span class="soluk">({e(ayet_etiketi(y))})</span></p>')
        ic.append(f'<p class="oz soluk">{e(" ".join(x["oz"]["tr"].split()))}</p>')
        for n in x.get("tefsir_notlari") or []:
            if n.get("not"):
                ic.append(f'<p><b>Risale:</b> {e(" ".join(n["not"].split()))}</p>')
        parca.append(f'<div class="derleme-vech">{"".join(ic)}</div>')
    return "".join(parca)


def katalog(veri: Veri) -> str:
    bolumler = []
    for tur in KATALOG_TURLERI:
        kartlar = veri.kartlar(tur)
        if not kartlar:
            continue
        if tur == "ayet":
            gruplar = defaultdict(list)
            for d in kartlar:
                gruplar["derleme" if ortak.derleme_mi(d["v"]) else ayet_grubu(d["v"])].append(d)
            ic = ""
            for g in ("Hiç bakmazlar mı?", "Hiç düşünmezler mi?", "Hiç akletmezler mi?", "Üzerine yemin edilenler", "derleme", "RisoNur"):
                if g == "derleme":   # derleme kartı (K-047, ör. Mucizeler): adı başlık olur
                    ic += "".join(kart_html(veri, d) for d in sorted(gruplar[g], key=lambda d: d["ad_tr"] or ""))
                elif gruplar.get(g):
                    sirali = sorted(gruplar[g], key=lambda d: (d["v"]["sure"]["numara"], d["v"]["ayetler"]["baslangic"]))
                    ic += f'<h3 class="grup">{e(g)} ({len(sirali)})</h3>' + "".join(kart_html(veri, d) for d in sirali)
        elif tur == "risale":   # Külliyat sırası: eser, Söz/Mektûb/Lem'a/Şuâ, kitaptaki yer (K-063)
            eserler: dict = defaultdict(dict)
            for d in sorted(kartlar, key=lambda d: ortak.risale_kart_sirasi(d["v"])):
                yer = d["v"].get("yer") or {}
                parca = str(yer.get("metin_id") or "").split("/")
                ad = str(yer.get("bolum") or "").split(" › ")[0].strip() or "/".join(parca[:2]) or "Yeri yazılmamış"
                eserler[parca[0]].setdefault(("/".join(parca[:2]), ad), []).append(d)
            ic = ""
            for eser, kisimlar in eserler.items():   # kısım kapalı gelir; tıklayınca kartları açılır
                ic += f'<h3 class="grup">{e(ortak.ESER_ADI.get(eser, eser or "Yeri yazılmamış"))} ({sum(map(len, kisimlar.values()))})</h3>'
                ic += "".join(f'<details class="kisim"><summary>{e(ad)} <span>{len(liste)}</span></summary>'
                              + "".join(kart_html(veri, d) for d in liste) + "</details>"
                              for (_, ad), liste in kisimlar.items())
        else:
            ic = "".join(kart_html(veri, d) for d in sorted(kartlar, key=lambda d: d["ad_tr"] or ""))
        bolumler.append(f'<section data-bolum="{tur}"><h2>{e(TUR_ADI[tur])} ({len(kartlar)})</h2>{ic}</section>')
    dugmeler = '<button class="secili" data-tur="">Hepsi</button>' + "".join(
        f'<button data-tur="{t}">{e(TUR_ADI[t])}</button>' for t in KATALOG_TURLERI)
    govde = f"""<div class="suzgec"><input id="ara" type="search" placeholder="Ara: ad, öz, sure…">{dugmeler}</div>
{''.join(bolumler)}"""
    betik = """<script>
(function(){var tur='',ara=document.getElementById('ara');
function suz(){var q=ara.value.toLowerCase().trim();
document.querySelectorAll('article.kart').forEach(function(k){
var g=(!tur||k.dataset.tur===tur)&&(!q||k.dataset.ara.indexOf(q)>=0);k.style.display=g?'':'none';});
document.querySelectorAll('section[data-bolum]').forEach(function(s){
s.style.display=s.querySelector('article.kart:not([style*="none"])')?'':'none';});
document.querySelectorAll('details.kisim').forEach(function(x){
var g=x.querySelector('article.kart:not([style*="none"])');x.style.display=g?'':'none';
if(q){x.open=!!g;}else if(x.dataset.aranan){x.open=false;}x.dataset.aranan=q?'1':'';});}
ara.addEventListener('input',suz);
document.querySelectorAll('.suzgec button').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('.suzgec button').forEach(function(x){x.classList.remove('secili');});
b.classList.add('secili');tur=b.dataset.tur;suz();});});
function adres(){var h=decodeURIComponent(location.hash.slice(1)),b=document.querySelector('.suzgec button[data-tur="'+h+'"]');
if(b){b.click();return;}var k=h&&document.getElementById(h);
if(k){for(var x=k.parentElement;x;x=x.parentElement){if(x.tagName==='DETAILS'){x.open=true;}}k.scrollIntoView();}}
window.addEventListener('hashchange',adres);adres();})();
</script>"""
    mathjax = '\n<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>'
    return sayfa(veri, "manevi.html", "Manevi", govde, bas_ek=mathjax, son_ek=betik)


# --- İlişki haritası ------------------------------------------------------------------

RENK = {"ayet": "#24804f", "hadis": "#0f766e", "risale": "#6d28d9", "yasa": "#2563c9", "kavram": "#9a9a9a", "olgu": "#c27803",
        "esma": "#9b1c47", "maksad": "#1e3a5f"}


def harita(veri: Veri) -> str:
    dugumler, kenarlar = [], []
    kavram_kullanim = Counter(b["kavram"] for b in veri.kavram_bag)
    for d in veri.dugum.values():
        if d["tur"] == "kavram" and not kavram_kullanim.get(d["id"]):
            continue
        etiket = d["ad_tr"] or d["id"]
        if d["tur"] == "ayet" and not ortak.derleme_mi(d["v"]):   # derleme kartı adıyla görünür (K-047)
            etiket = ayet_etiketi(d["v"])
        dugumler.append({"id": d["id"], "label": etiket, "group": d["tur"], "title": f'{TUR_ADI[d["tur"]]}: {d["ad_tr"] or d["id"]}',
                         "adres": "" if d["tur"] == "kavram" else (f'olgular.html#{d["id"]}' if d["tur"] == "olgu" else
                                   f'esma.html#{d["id"]}' if d["tur"] == "esma" else
                                   f'maksad.html#{d["id"]}' if d["tur"] == "maksad" else kart_adresi(veri, d["id"])),
                         "color": RENK[d["tur"]], "shape": {"olgu": "diamond", "esma": "star", "maksad": "hexagon"}.get(d["tur"], "dot"),
                         "size": 9 if d["tur"] == "kavram" else 12 if d["tur"] == "olgu" else 15 if d["tur"] == "esma" else 20 if d["tur"] == "maksad" else 16,
                         "font": {"size": 11 if d["tur"] == "kavram" else 14, "color": "#555" if d["tur"] == "kavram" else "#222"}})
    for k in veri.kenar:
        kenarlar.append({"from": k["kaynak"], "to": k["hedef"], "label": k["tur"], "katman": "baglanti",
                         **({"arrows": "to"} if veri.turler.get(k["tur"], {}).get("yonlu", 1) else {}),
                         "dashes": k["kuran"] == "ekip_yorumu", "width": 2.5 if k["kuran"] == "kaynak_metin" else 1.8,
                         "color": {"color": "#3b3428"}, "font": {"size": 11, "align": "middle"},
                         "title": f'{k["tur"]} · {KURAN_ADI.get(k["kuran"], k["kuran"])} · güven: {k["guven"]}'})
    for b in veri.kavram_bag:
        kenarlar.append({"from": b["dugum"], "to": b["kavram"], "katman": "kavram", "width": 0.6,
                         "color": {"color": "#c9c3b5"}, "title": b["nereden"]})
    for b in {(b["dugum"], b["olgu"]) for b in veri.olgu_bag}:
        kenarlar.append({"from": b[0], "to": b[1], "katman": "olgu", "width": 1,
                         "color": {"color": "#e2b46a"}, "title": "olgu"})
    for b in ({(a["esma"], a["olgu"]) for a in veri.esma_atif}
              | {(c["esma"], c["olgu"]) for c in veri.esma_cevsen if c["olgu"]}):   # isim → olgu (K-053, K-054)
        kenarlar.append({"from": b[0], "to": b[1], "katman": "esma", "width": 1,
                         "color": {"color": "#d48aa3"}, "title": "Esmâ"})
    for d in veri.maksadlar():   # ikinci kat → bağlı olduğu maksat (K-067)
        if d["v"].get("ust"):
            kenarlar.append({"from": d["id"], "to": f'maksad.{d["v"]["ust"]}', "katman": "maksad", "width": 2,
                             "color": {"color": "#1e3a5f"}, "title": "ikinci kat"})
    for b in {(a["dugum"], a["maksad"]) for a in veri.maksad_atif}:   # kart → maksat (K-067)
        kenarlar.append({"from": b[0], "to": b[1], "katman": "maksad", "width": 1.2,
                         "color": {"color": "#8aa1bd"}, "title": "maksat"})
    for a in veri.aday:
        if a["durum"] != "bekliyor":
            continue
        kenarlar.append({"from": a["a"], "to": a["b"], "katman": "aday", "dashes": [4, 6], "width": 1.4,
                         "label": a["tur_onerisi"] or "", "color": {"color": "#d98c1f"}, "font": {"size": 10, "color": "#b06f10"},
                         "title": f'aday · {a["yontem"]} · skor {a["skor"]:.2f}'})
    lejant = "".join(f'<span><i style="background:{RENK[t]}"></i>{e(TUR_ADI[t])}</span>' for t in (*TUR_SIRASI, "olgu", "esma", "maksad", "kavram"))
    govde = f"""<h1>İlişki haritası</h1>
<p class="alt">Bilimsel yasalar, Kur'anî hakikatler, Risale-i Nur'un açıkladığı hadisler ve Risale-i Nur'daki kanunlar:
her biri kendi ölçütüyle derlenen ve türü belli bağlantılarla birbirine bağlanan bir bilgi çizgesi.</p>
<p class="soluk">Kartlar, kavramlar ve aralarındaki ilişkiler. Düğüme tıklayınca adı, çift tıklayınca kartın sayfası açılır.
Düz çizgi: metnin kurduğu bağlantı · kesik çizgi: ekip yorumu · turuncu kesik: incelenmemiş keşif adayı · ince gri: kavram bağı
· sarı: olgu bağı (eşkenar dörtgen düğümler olgulardır; K-049) · pembe: isim bağı (yıldızlar Esmâ'dır; K-053)
· mavi: maksat bağı (altıgenler manevi çekirdeklerdir; K-067).</p>
<div class="suzgec"><label><input type="checkbox" id="k-olgu" checked> Olgu bağları</label>
<label><input type="checkbox" id="k-esma" checked> Esmâ bağları</label>
<label><input type="checkbox" id="k-maksad" checked> Maksat bağları</label>
<label><input type="checkbox" id="k-kavram" checked> Kavram bağları</label>
<label><input type="checkbox" id="k-aday" checked> Keşif adayları</label><span class="lejant">{lejant}</span></div>
<div id="harita"></div>
<p id="secim" class="soluk">Bir düğüme tıklayın.</p>"""
    betik = f"""<script src="https://cdn.jsdelivr.net/npm/vis-network@9.1.9/standalone/umd/vis-network.min.js"></script>
<script>
(function(){{
var dugumler=new vis.DataSet({json.dumps(dugumler, ensure_ascii=False)});
var tum={json.dumps(kenarlar, ensure_ascii=False)};
tum.forEach(function(k,i){{k.id=i;}});
var kenarlar=new vis.DataSet(tum);
function suz(){{var kv=document.getElementById('k-kavram').checked, ad=document.getElementById('k-aday').checked,
ol=document.getElementById('k-olgu').checked, es=document.getElementById('k-esma').checked,
mk=document.getElementById('k-maksad').checked;
kenarlar.forEach(function(k){{var gizli=(k.katman==='kavram'&&!kv)||(k.katman==='aday'&&!ad)||(k.katman==='olgu'&&!ol)||(k.katman==='esma'&&!es)||(k.katman==='maksad'&&!mk);
if(k.hidden!==gizli)kenarlar.update({{id:k.id,hidden:gizli}});}});}}
document.getElementById('k-kavram').addEventListener('change',suz);
document.getElementById('k-aday').addEventListener('change',suz);
document.getElementById('k-olgu').addEventListener('change',suz);
document.getElementById('k-esma').addEventListener('change',suz);
document.getElementById('k-maksad').addEventListener('change',suz);
var ag=new vis.Network(document.getElementById('harita'),{{nodes:dugumler,edges:kenarlar}},
{{physics:{{solver:'forceAtlas2Based',forceAtlas2Based:{{gravitationalConstant:-45,springLength:110}},stabilization:{{iterations:300}}}},
interaction:{{hover:true,tooltipDelay:120}},edges:{{smooth:{{type:'continuous'}}}}}});
var secim=document.getElementById('secim');
ag.on('click',function(p){{if(!p.nodes.length)return;var d=dugumler.get(p.nodes[0]);
var kavram=String(d.id).indexOf('kavram.')===0;
secim.innerHTML='<b>'+d.title.replace(/</g,'&lt;')+'</b>'+(d.adres?' · <a href="'+d.adres+'">sayfasını aç</a>':'');}});
ag.on('doubleClick',function(p){{if(!p.nodes.length)return;var d=dugumler.get(p.nodes[0]);if(d.adres)location.href=d.adres;}});
}})();
</script>"""
    return sayfa(veri, "harita.html", "İlişki haritası", govde, son_ek=betik)


# --- Keşif adayları -------------------------------------------------------------

def adaylar(veri: Veri, dizin: Path) -> str:
    with open(dizin / "adaylar.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kimlik", "yontem", "a", "b", "skor", "tur_onerisi", "durum", "kanit"])
        for a in veri.aday:
            w.writerow([a["kimlik"], a["yontem"], a["a"], a["b"], a["skor"], a["tur_onerisi"] or "", a["durum"], a["kanit"]])

    def kart(kid):
        return f'<a href="{e(kart_adresi(veri, kid))}">{e(veri.ad(kid))}</a><br><span class="soluk">{e(kid)}</span>'

    def kanit(a):
        k = a["kanit_v"]
        if "ortak_kavramlar" in k:
            return "ortak kavram: " + ", ".join(e(veri.ad(f"kavram.{x}")) for x in k["ortak_kavramlar"])
        if "ortak_ayetler" in k:
            return "ortak ayet: " + ", ".join(e(x) for x in k["ortak_ayetler"])
        if "ortak_terimler" in k:
            return "ortak terimler: " + ", ".join(e(x) for x in k["ortak_terimler"])
        return e(json.dumps(k, ensure_ascii=False))

    def turler(a):
        return "<br>".join(f'{e(t["tur"])} ({e(veri.dugum[t["kaynak"]]["tur"])}→{e(veri.dugum[t["hedef"]]["tur"])})'
                           + ("" if t.get("ekip_yorumu_olur", True) else
                              " <i>yalnız kaynak metinle</i>" if t.get("yalniz_kaynak_metin") else " <i>ekip yorumuyla kurulamaz</i>")
                           for t in a["turler_v"])

    bolumler = []
    for durum, ad in ADAY_DURUM.items():
        grup = [a for a in veri.aday if a["durum"] == durum]
        if not grup:
            continue
        satir = "".join(
            f'<tr><td>{a["skor"]:.3f}</td><td>{e(a["yontem"])}</td><td>{kart(a["a"])}</td><td>{kart(a["b"])}</td>'
            f'<td>{kanit(a)}{("<br><span class=soluk>" + e(a["karar_gerekce"]) + "</span>") if a["karar_gerekce"] else ""}</td>'
            f'<td>{turler(a)}{("<br><b>öneri: " + e(a["tur_onerisi"]) + "</b>") if a["tur_onerisi"] else ""}</td>'
            f'<td><code>{e(a["kimlik"])}</code></td></tr>' for a in grup)
        bolumler.append(f"<h2>{e(ad)} ({len(grup)})</h2><table><tr><th>Skor</th><th>Yöntem</th><th>Kart</th><th>Kart</th>"
                        f"<th>Neden</th><th>Kurulabilecek türler</th><th>Aday kimliği</th></tr>{satir}</table>")
    basari = "".join(f'<tr><td>{e(b["yontem"])}</td>' + "".join(
        f"<td>{'' if b[k] is None else b[k]}</td>" for k in ("onerilen", "bekleyen", "kabul", "ret", "ertelenen", "zaten_bagli", "isabet"))
        + "</tr>" for b in veri.basari)
    govde = f"""<h1>Keşif adayları</h1>
<p class="uyari"><b>Makine önerisi, incelenmemiş.</b> Bir aday bir iddia değildir: “bu iki karta bir insan baksın”
demektir. Bağlantının türünü, yönünü ve dayanağını inceleyen kişi seçer (K-023). Kabul: bağlantıyı
<code>baglantilar/</code> altındaki dosyaya ekleyin ve <code>aday</code> alanına kimliği yazın. Ret veya erteleme:
<code>adaylar/kararlar.yaml</code> dosyasına bir kayıt ekleyin.</p>
<p class="soluk">Tablo olarak: <a href="adaylar.csv">adaylar.csv</a></p>
<h2>Yöntemlerin isabeti</h2>
<table><tr><th>Yöntem</th><th>Önerilen</th><th>Bekleyen</th><th>Kabul</th><th>Ret</th><th>Ertelenen</th><th>Zaten bağlı</th><th>İsabet</th></tr>{basari}</table>
{''.join(bolumler) or '<p>Aday yok.</p>'}"""
    return sayfa(veri, "adaylar.html", "Keşif adayları", govde)


# --- Veritabanı ----------------------------------------------------------------------

def veritabani(veri: Veri) -> str:
    def lisans(k):
        bag = f' · <a href="{e(k["lisans_url"])}">lisans</a>' if k["lisans_url"] else ""
        return e(k["lisans"] or "") + bag

    korpus = "".join(
        f'<tr><td><code>{e(k["ad"])}</code><br>{e(k["baslik"] or "")}</td><td>{e(k["tur"] or "")}</td>'
        f'<td>{e(k["surum"] or "")}</td><td>{k["satir_sayisi"]:,}</td><td>{lisans(k)}</td></tr>'
        for k in veri.korpus)
    capraz = "".join(
        f'<li><b>{e(c["tur"])}</b>: {e(c["korpus_a"])} ↔ {e(c["korpus_b"])}: {c["esit"]}/{c["n"]} ayet aynı'
        + (f', ortalama benzerlik {c["ort"]:.2f}' if c["ort"] is not None else "") + "</li>" for c in veri.capraz)
    tablolar = "".join(f"<tr><td><code>{e(t)}</code></td><td>{n:,}</td></tr>" for t, n in veri.tablolar)
    govde = f"""<h1>Veritabanı</h1>
<p class="alt">Kartlar, kavramlar, bağlantılar, keşif adayları ve dış korpuslar tek bir SQLite dosyasında.
Her birleştirmede git'teki YAML dosyalarından baştan derlenir (K-021); elle değiştirilmez.</p>
<div class="kutular">
<a class="kutu" href="nizam.db" download><h3>⬇ nizam.db</h3><p>{veri.boyut / 1e6:.1f} MB · SQLite</p></a>
<a class="kutu" href="https://sqlitebrowser.org/"><h3>DB Browser for SQLite</h3><p>Windows'ta açmak ve sorgulamak için ücretsiz program.</p></a>
<a class="kutu" href="{DEPO}/blob/main/notlar/mimari.md"><h3>Mimari notu</h3><p>Katmanlar, kimlikler, tablolar, korpuslar ve keşif döngüsü.</p></a>
</div>
<h2>Korpuslar</h2>
<p class="soluk">Yayınlanan dosyada yalnız yayımlanmasına izin verilen korpuslar vardır; Tanzil'in Diyanet meali ve
sunnah.com koleksiyonlarının tamamı yalnız yerelde ve sunucuda durur.</p>
<table><tr><th>Korpus</th><th>Tür</th><th>Sürüm</th><th>Kayıt</th><th>Lisans</th></tr>{korpus}</table>
<h2>Çapraz denetim</h2><ul>{capraz or "<li>Yok</li>"}</ul>
<h2>Tablolar</h2>
<table><tr><th>Tablo</th><th>Satır</th></tr>{tablolar}</table>
<p class="soluk">Görünümler: {", ".join(f"<code>{e(g)}</code>" for g in veri.gorunumler)}</p>
<h2>Örnek sorgular</h2>
<pre>-- Bir kartın bütün ilişkileri (bağlantılar, kavram bağları, bekleyen adaylar)
SELECT * FROM iliski WHERE a = 'yasa.larmor' OR b = 'yasa.larmor';

-- Kur'an'da harf iskeletiyle arama (ör. 75:1'in ikinci kelimesi: "lâ uksimu" yeminleri)
SELECT sure, ayet FROM ayet_ara
WHERE ayet_ara MATCH (SELECT substr(iskelet, instr(iskelet, ' ') + 1, 4) FROM ayet
                      WHERE sure = 75 AND ayet = 1 AND korpus = 'tanzil-uthmani')
  AND korpus = 'tanzil-uthmani';

-- Diyanet mealinde kelime arama
SELECT sure, ayet, metin FROM meal_ara WHERE meal_ara MATCH 'yörüngeler';

-- Keşif yöntemlerinin isabeti
SELECT * FROM yontem_basarisi;</pre>"""
    return sayfa(veri, "veritabani.html", "Veritabanı", govde)


# --- Ana sayfa -------------------------------------------------------------------------

def ana_sayfa(veri: Veri) -> str:
    say = Counter(d["tur"] for d in veri.dugum.values())
    # Her sayı, gösterdiği şeyin sayfasına gider; Manevi'deki türler adresteki #tür ile süzülür
    def kutular(liste):
        return "".join(f'<a class="sayi" href="{e(h)}"><b>{n:,}</b><span>{e(a)}</span></a>' for n, a, h in liste)
    # Köprü (K-049): Manevi (ayet, hadis, Risale) ← Olgular → Maddi (bilimsel yasalar)
    manevi = kutular([(say["ayet"], "Ayetler", "manevi.html#ayet"), (say["hadis"], "Hadisler", "manevi.html#hadis"),
                      (say["risale"], "RisoNur", "manevi.html#risale")])
    kopru = kutular([(say["olgu"], "Olgular", "olgular.html")])
    maddi = kutular([(say["yasa"], "Bilimsel", "maddi/index.html")])
    esma = kutular([(say["esma"], "İsim", "esma.html"),
                    (len({a["olgu"] for a in veri.esma_atif} | {c["olgu"] for c in veri.esma_cevsen if c["olgu"]}),
                     "İsme dayanan olgu", "esma.html")])
    maksad = kutular([(say["maksad"], "Maksat", "maksad.html"),
                      (len({a["dugum"] for a in veri.maksad_atif}), "Maksada bağlı kart", "maksad.html")])
    # "Çizge ve keşif" kutuları (kavramlar, bağlantılar, keşif adayları) Faz 1 boyunca ana sayfada yok (K-052);
    # sayfaları duruyor: İlişki haritası, Durum ve Veritabanı'ndan ulaşılır
    govde = f"""<p class="cerceve-giris">Kâinat ve Kur'an, aynı Zât'ın birbirini tefsir eden iki eseri. Biri kudretin eseri,
diğeri kelâmın.</p>
<div class="ust-katman">
<section class="kanat k-esma"><h2>Esmâ · temel</h2><div class="sayilar">{esma}</div></section>
<section class="kanat k-maksad"><h2>Maksatlar · çekirdek</h2><div class="sayilar">{maksad}</div></section>
</div>
<div class="esma-ok" aria-hidden="true">↓</div>
<div class="kopru">
<section class="kanat k-manevi"><h2>Manevi</h2><div class="sayilar">{manevi}</div></section>
<div class="ok" aria-hidden="true">⟷</div>
<section class="kanat k-kopru"><h2>Köprü</h2><div class="sayilar">{kopru}</div></section>
<div class="ok" aria-hidden="true">⟷</div>
<section class="kanat k-maddi"><h2>Maddi</h2><div class="sayilar">{maddi}</div></section>
</div>"""
    return sayfa(veri, "index.html", "Ana sayfa", govde)


# --- Olgular: manevi hakikat ile bilimsel yasa arasındaki köprü (K-049) -------------------

def olgular_sayfasi(veri: Veri) -> str:
    kaynak, yerler = defaultdict(list), defaultdict(list)
    for b in veri.olgu_bag:
        kaynak[b["olgu"]].append(b)
    for y in veri.olgu_yer:
        yerler[y["olgu"]].append(y)
    isim_kart, isim_yer = defaultdict(list), defaultdict(list)   # Esmâ (K-053)
    for a in veri.esma_atif:
        (isim_kart[(a["dugum"], a["olgu"], a["vech"], a["yer_metin_id"])] if a["dugum"] else isim_yer[(a["olgu"], a["yer_metin_id"])]).append(a)

    cevsen = defaultdict(dict)   # olgu -> (metin_id, ifade) -> {bab, isimler} (K-054)
    for c in veri.esma_cevsen:
        if c["olgu"]:
            cevsen[c["olgu"]].setdefault((c["metin_id"], c["ifade"]), {"bab": c["bab"], "isimler": []})["isimler"].append(c["esma"])

    def isimler(liste, notu):
        if liste:
            adlar = list(dict.fromkeys(a["esma"] for a in liste))
            return (' <span class="isimler">· ' + ", ".join(
                f'<a href="esma.html#{e(i)}" title="{e("; ".join(a["ifade"] for a in liste if a["esma"] == i))}">{e(veri.ad(i))}</a>'
                for i in adlar) + "</span>")
        return f' <span class="soluk">· {e(notu)}</span>' if notu else ""
    gruplar: dict[str, list[dict]] = defaultdict(list)
    for d in veri.olgular():
        alan = (d["v"].get("alan") or ["diger"])[0]
        gruplar[ETIKET.get(alan, alan)].append(d)
    bolumler = []
    for alan in sorted(gruplar, key=lambda a: a.casefold()):
        kartlar = []
        for d in sorted(gruplar[alan], key=lambda d: (d["ad_tr"] or "").casefold()):
            satir, gorulen = [], set()
            for b in sorted(kaynak[d["id"]], key=lambda b: (TUR_SIRASI.index(veri.dugum[b["dugum"]]["tur"]), kart_sirasi(veri, b["dugum"]))):
                k = veri.dugum[b["dugum"]]
                vech = next((x["ad"] for x in k["v"].get("vecheler") or [] if x.get("id") == b["vech"]), None) if b["vech"] else None
                anahtar = (b["dugum"], vech, b["ozellik"])
                if anahtar in gorulen:
                    continue
                gorulen.add(anahtar)
                ad = ayet_etiketi(k["v"]) + " · " + (k["ad_tr"] or "") if k["tur"] == "ayet" else (k["ad_tr"] or b["dugum"])
                satir.append(f'<li><span class="rozet">{e(TUR_ADI[k["tur"]])}</span> '
                             f'<a href="{e(kart_adresi(veri, b["dugum"]))}">{e(ad)}</a>'
                             + (f' <span class="soluk">› {e(vech)}</span>' if vech else "")
                             + (f' <span class="rozet">{e(ROL_ADI.get(b["rol"], b["rol"]))}</span>' if b["rol"] else "")
                             + (f' <span class="soluk">— {e(b["ozellik"])}</span>' if b["ozellik"] else "")
                             + isimler(isim_kart[(b["dugum"], b["olgu"], b["vech"], b["metin_id"])], b["esma_notu"]) + "</li>")
            for y in yerler[d["id"]]:   # kart açılmayan Risale yerleri (K-051)
                satir.append(f'<li><span class="rozet">{e(TUR_ADI["risale"])}</span> {e(y["bolum"])} '
                             f'<span class="rozet">{e(ROL_ADI["ornek"])}</span> <span class="soluk">— {e(y["ozellik"])}</span>'
                             + isimler(isim_yer[(y["olgu"], y["metin_id"])], y["esma_notu"]) + "</li>")
            cevsen_satir = [
                f'<li><span class="rozet cevsen">Cevşen {c["bab"]}. bab</span> <span class="ar-kisa" lang="ar">{e(ifade)}</span>'
                ' <span class="isimler">· ' + ", ".join(f'<a href="esma.html#{e(i)}">{e(veri.ad(i))}</a>' for i in c["isimler"])
                + "</span></li>" for (_, ifade), c in cevsen[d["id"]].items()]
            alanlar = ", ".join(ETIKET.get(a, a) for a in d["v"].get("alan") or [])
            ara = " ".join([d["ad_tr"] or "", d["oz_tr"] or "", alanlar]
                           + [b["ozellik"] or "" for b in kaynak[d["id"]]] + [y["ozellik"] for y in yerler[d["id"]]]).lower()
            kartlar.append(
                f'<article class="kart t-olgu" id="{e(d["id"])}" data-ara="{e(ara)}"><h3>{e(d["ad_tr"] or d["id"])}</h3>'
                f'<div class="kunye"><span class="rozet">{e(alanlar)}</span><span class="rozet">{e(DURUM_ADI.get(d["durum"], d["durum"] or ""))}</span>'
                f'<a href="{DOSYA_URL}{e(d["dosya"])}">sözlük dosyası</a></div>'
                f'<p class="oz">{e(d["oz_tr"] or "")}</p>'
                + (f'<p><b>Esmâ, Cevşen\'de:</b></p><ul class="kaynak">{"".join(cevsen_satir)}</ul>' if cevsen_satir else "")
                + f'<p><b>Manevi:</b> {len(satir)} yer</p><ul class="kaynak">{"".join(satir)}</ul>'
                '<p class="soluk"><b>Maddi:</b> bilimsel yasaya bağı Faz 2\'de kurulacak (K-040).</p></article>')
        bolumler.append(f'<section><h2>{e(alan)} ({len(kartlar)})</h2>{"".join(kartlar)}</section>')
    govde = f"""<h1>Olgular</h1>
<p class="alt">Kur'an, hadis ve Risale-i Nur'un vurguladığı maddi olgular. Her olgu bir köprüdür: bir yanında onu anan
ayet, hadis ve Risale kartları (dayandığı manevi hakikat), öbür yanında açıklayan bilimsel yasa (K-049).
Hadislerdeki hârika hâdiselerde olgu, hâdisenin aştığı olağan işleyiştir. Her yerin yanında metnin olguda vurguladığı
özellik ve olgunun dayandığı isim yazar (<a href="esma.html">Esmâ</a>, K-053); Cevşenü'l-Kebîr olguyu ya da olguda
görünen işi anıyorsa o ifade ve çağırdığı isim en üstte durur (K-054, K-055); yasa bu özelliği açıklar. <i>Dayanak</i>: hakikat olgunun işleyişine dayanıyor; <i>örnek</i>: olgu benzetme
olarak geçiyor; kartı olmayan Risale yerleri örnektir (K-051).</p>
<div class="suzgec"><input id="ara" type="search" placeholder="Ara: olgu, tanım, alan, özellik…"></div>
{"".join(bolumler)}"""
    betik = """<script>
(function(){var ara=document.getElementById('ara');ara.addEventListener('input',function(){
var q=ara.value.toLowerCase().trim();document.querySelectorAll('article.kart').forEach(function(k){
k.style.display=(!q||k.dataset.ara.indexOf(q)>=0)?'':'none';});
document.querySelectorAll('main section').forEach(function(s){
s.style.display=s.querySelector('article.kart:not([style*="none"])')?'':'none';});});})();
</script>"""
    return sayfa(veri, "olgular.html", "Olgular", govde, son_ek=betik)


# --- Esmâ: temel katman (K-053) ------------------------------------------------------

def maksad_sayfasi(veri: Veri) -> str:
    """Manevi çekirdekler (K-067): her maksat, ona dayanan kartlar (metnin andığı ifadeyle) ve o kartlardan
    olgulara ve isimlere giden yollar. Faz 2'de olgulardan yasalara uzanır."""
    atif = defaultdict(list)
    for a in veri.maksad_atif:
        atif[a["maksad"]].append(a)
    olgu_kart = defaultdict(set)
    for b in veri.olgu_bag:
        olgu_kart[b["dugum"]].add(b["olgu"])
    isim_kart = defaultdict(set)
    for h in veri.esma_hakikat:
        isim_kart[h["dugum"]].add(h["esma"])
    for a in veri.esma_atif:
        if a["dugum"]:
            isim_kart[a["dugum"]].add(a["esma"])
    bolumler = []
    sira = {"maksad.tevhid": 0, "maksad.nubuvvet": 1, "maksad.hasir": 2, "maksad.adalet-ibadet": 3}
    ustler = [d for d in veri.maksadlar() if not d["v"].get("ust")]
    sirali = []
    for d in sorted(ustler, key=lambda d: (sira.get(d["id"], 9), d["ad_tr"] or "")):
        sirali.append(d)   # ikinci kat, bağlı olduğu maksadın hemen ardından
        sirali += sorted((x for x in veri.maksadlar() if x["v"].get("ust") == d["id"].split(".", 1)[1]),
                         key=lambda x: x["ad_tr"] or "")
    for d in sirali:
        kartlar = defaultdict(list)
        for a in atif[d["id"]]:
            kartlar[a["dugum"]].append(a)
        satir = []
        for kid, liste in sorted(kartlar.items(), key=lambda t: ortak.risale_kart_sirasi(veri.dugum[t[0]]["v"])):
            k = veri.dugum[kid]
            yer = (k["v"].get("yer") or {}).get("bolum") or ""
            ifade = "; ".join(dict.fromkeys(f'“{a["ifade"]}”' for a in liste))
            olgular = ", ".join(f'<a href="olgular.html#{e(o)}">{e(veri.ad(o))}</a>'
                                for o in sorted(olgu_kart[kid], key=lambda o: veri.ad(o).casefold()))
            isimler = ", ".join(f'<a class="isim" href="esma.html#{e(i)}">{e(veri.ad(i))}</a>'
                                for i in sorted(isim_kart[kid], key=lambda i: veri.ad(i).casefold()))
            satir.append(f'<li><a href="{e(kart_adresi(veri, kid))}">{e(k["ad_tr"] or kid)}</a> '
                         f'<span class="soluk">({e(yer)}) {e(ifade)}</span>'
                         + (f'<br><span class="soluk">Olgular:</span> {olgular}' if olgular else '<br><span class="soluk">Olgusu yok: henüz bilime köprü değil.</span>')
                         + (f'<br><span class="soluk">İsimler:</span> {isimler}' if isimler else "") + "</li>")
        altlar = [x for x in veri.maksadlar() if x["v"].get("ust") == d["id"].split(".", 1)[1]]
        alt_html = ("<p><b>İkinci kat:</b> " + ", ".join(f'<a href="#{e(x["id"])}">{e(x["ad_tr"])}</a>' for x in altlar) + "</p>") if altlar else ""
        ust = d["v"].get("ust")
        if ust:
            alt_html += f'<p><b>Bağlı olduğu maksat:</b> <a href="#maksad.{e(ust)}">{e(veri.ad("maksad." + ust))}</a> (ikinci kat)</p>'

        kaynak = d["v"].get("kaynak") or {}
        not_html = f'<p class="soluk">{e(d["v"]["not"])}</p>' if d["v"].get("not") else ""
        bolumler.append(
            f'<article class="kart t-maksad{" alt-kat" if d["v"].get("ust") else ""}" id="{e(d["id"])}"><h3>{e(d["ad_tr"])}</h3>'
            f'<div class="kunye"><span class="rozet">{e(d["ad_en"] or "")}</span>'
            f'<span class="rozet">{e(DURUM_ADI.get(d["durum"], d["durum"] or ""))}</span>'
            f'<a href="{DOSYA_URL}{e(d["dosya"])}">sözlük dosyası</a></div>'
            f'<p class="soluk">Anış sözleri: {e(", ".join(d["v"].get("anis") or []))}</p>' + not_html + alt_html
            + (f'<p><b>Bu maksada dayanan kartlar:</b> {len(satir)}</p><ul class="kaynak">{"".join(satir)}</ul>'
               if satir else '<p class="soluk">Henüz bir kartta anılmadı.</p>') + "</article>")
    notlu = [d for d in veri.kartlar("risale") if d["v"].get("maksad_notu")]
    notlu_html = ("<h2>Maksadı bağlamda anılmayan kartlar</h2><ul>" + "".join(
        f'<li><a href="{e(kart_adresi(veri, d["id"]))}">{e(d["ad_tr"])}</a></li>' for d in notlu) + "</ul>") if notlu else ""
    govde = f"""<p class="alt">Manevi çekirdekler: Kur'an'ın takip ettiği asıl maksatlar, Risale'nin kendi sayışıyla
(Tevhid, Nübüvvet, Haşir, Adâlet ile İbâdet; İşârâtü'l-İ'câz, Sûre-i Fâtiha; e-Risale). Kur'an eserlerden ve fiillerden
Esmâ'yı çıkarır ya da haşir ve tevhid gibi bir maksadı ispat eder (Sözler, Yirmibeşinci Söz). Her Risale kartı, metnin
o bağlamda andığı maksada bağlanır (K-067); olgusu olan kart aynı zamanda bilime köprüdür.</p>
{"".join(bolumler)}{notlu_html}"""
    return sayfa(veri, "maksad.html", "Maksatlar", govde)


def esma_sayfasi(veri: Veri) -> str:
    atif, fen, cevsen_yeri, cevsen_olgu = defaultdict(list), defaultdict(list), {}, defaultdict(list)
    for a in veri.esma_atif:
        atif[a["esma"]].append(a)
    for c in veri.esma_cevsen:   # K-054
        if c["olgu"]:
            cevsen_olgu[c["esma"]].append(c)
        else:
            cevsen_yeri[c["esma"]] = c
    for f in veri.esma_fen:
        fen[f["esma"]].append(f)
    hakikat = defaultdict(list)   # K-065
    for h in veri.esma_hakikat:
        hakikat[h["esma"]].append(h)
    kartlar = []
    def olgu_sayisi(i):
        return len({a["olgu"] for a in atif[i]} | {c["olgu"] for c in cevsen_olgu[i]})
    for d in sorted(veri.esmalar(), key=lambda d: (-olgu_sayisi(d["id"]), (d["ad_tr"] or "").casefold())):
        olgular = defaultdict(list)
        for a in atif[d["id"]]:
            olgular[a["olgu"]].append(a)
        satir = []
        for o, liste in sorted(olgular.items(), key=lambda t: veri.ad(t[0]).casefold()):
            yerler = []
            for a in liste:
                if a["dugum"]:
                    k = veri.dugum[a["dugum"]]
                    ad = ayet_etiketi(k["v"]) + " · " + (k["ad_tr"] or "") if k["tur"] == "ayet" else (k["ad_tr"] or a["dugum"])
                    yerler.append(f'<a href="{e(kart_adresi(veri, a["dugum"]))}">{e(ad)}</a> <span class="soluk">“{e(a["ifade"])}”</span>')
                else:
                    bolum = next((y["bolum"] for y in veri.olgu_yer if y["olgu"] == o and y["metin_id"] == a["yer_metin_id"]), a["yer_metin_id"])
                    yerler.append(f'{e(bolum)} <span class="soluk">“{e(a["ifade"])}”</span>')
            satir.append(f'<li><a href="olgular.html#{e(o)}">{e(veri.ad(o))}</a>: ' + "; ".join(dict.fromkeys(yerler)) + "</li>")
        fen_alanlari = defaultdict(list)
        for x in veri.fen_alan:
            fen_alanlari[x["fen"]].append(ETIKET.get(x["alan"], x["alan"]))
        fen_html = "".join(f'<li><b>{e(f["fen"])}</b> <span class="soluk">“{e(f["ifade"])}”</span>'
                           + (f' <span class="rozet">{e(", ".join(fen_alanlari[f["fen"]]))}</span>' if fen_alanlari[f["fen"]] else "")
                           + "</li>" for f in fen[d["id"]])
        cv_satir = [f'<li><a href="olgular.html#{e(c["olgu"])}">{e(veri.ad(c["olgu"]))}</a>: <span class="ar-kisa" lang="ar">{e(c["ifade"])}</span>'
                    f' <span class="soluk">({c["bab"]}. bab)</span></li>'
                    for c in sorted(cevsen_olgu[d["id"]], key=lambda c: veri.ad(c["olgu"]).casefold())]
        cy = cevsen_yeri.get(d["id"])
        cy_html = (f'<p class="cevsen"><b>Cevşen:</b> <span class="ar-kisa" lang="ar">{e(cy["ifade"])}</span> '
                   f'<span class="soluk">({cy["bab"]}. bab)</span></p>' if cy else "")
        not_html = f'<p class="soluk">{e(d["v"]["not"])}</p>' if d["v"].get("not") else ""
        hk_satir = []
        for h in hakikat[d["id"]]:
            k = veri.dugum[h["dugum"]]
            vech = next((x["ad"] for x in k["v"].get("vecheler") or [] if x.get("id") == h["vech"]), None) if h["vech"] else None
            temsil = next((t["ad"] for vc, _, ts, _ in ortak.risale_katmanlari(k["v"]) for t in ts if t["id"] == h["temsil"]), None)
            yer = " › ".join(x for x in (vech, ("temsil: " + temsil) if temsil else "hakikat") if x)
            hk_satir.append(f'<li><a href="{e(kart_adresi(veri, h["dugum"]))}">{e(k["ad_tr"] or h["dugum"])}</a> '
                            f'<span class="soluk">({e(yer)}) “{e(h["ifade"])}”</span></li>')
        ara = " ".join([d["ad_tr"] or "", d["ad_en"] or ""] + [veri.ad(o) for o in olgular]
                       + [veri.ad(c["olgu"]) for c in cevsen_olgu[d["id"]]]).lower()
        kartlar.append(
            f'<article class="kart t-esma" id="{e(d["id"])}" data-ara="{e(ara)}"><h3>{e(d["ad_tr"] or d["id"])}</h3>'
            f'<div class="kunye"><span class="rozet">{e(d["ad_en"] or "")}</span>'
            f'<span class="rozet">{e(DURUM_ADI.get(d["durum"], d["durum"] or ""))}</span>'
            f'<a href="{DOSYA_URL}{e(d["dosya"])}">sözlük dosyası</a></div>'
            + cy_html + not_html
            + (f'<p><b>Risale\'de bu ismi anan fen:</b></p><ul class="kaynak">{fen_html}</ul>' if fen_html else "")
            + (f'<p><b>Cevşen\'de olguyla birlikte:</b> {len(cv_satir)}</p><ul class="kaynak">{"".join(cv_satir)}</ul>' if cv_satir else "")
            + (f'<p><b>Metinlerde bağlamda anıldığı olgular:</b> {len(olgular)}</p><ul class="kaynak">{"".join(satir)}</ul>' if satir else "")
            + (f'<p><b>Risale kartlarının hakikat ve temsillerinde:</b> {len(hk_satir)}</p><ul class="kaynak">{"".join(hk_satir)}</ul>' if hk_satir else "")
            + ("" if satir or cv_satir or hk_satir else '<p class="soluk">Henüz bir olguda anılmadı.</p>') + "</article>")
    govde = f"""<p class="alt">“Herbir şeyin hakikati, bir isme veyâhut çok esmâya istinâd eder.” (Sözler, Otuzikinci Söz,
Üçüncü Mevkıf; e-Risale).</p>
<div class="suzgec"><input id="ara" type="search" placeholder="Ara: isim, olgu…"></div>
{"".join(kartlar)}"""
    betik = """<script>
(function(){var ara=document.getElementById('ara');ara.addEventListener('input',function(){
var q=ara.value.toLowerCase().trim();document.querySelectorAll('article.kart').forEach(function(k){
k.style.display=(!q||k.dataset.ara.indexOf(q)>=0)?'':'none';});});})();
</script>"""
    return sayfa(veri, "esma.html", "Esmâ", govde, son_ek=betik)


# --- Durum: ilerleme ve açık işler (K-037) ----------------------------------------

GEREKEN_HAKEM = {"bilim": "bilim", "ilahiyat": "ilahiyat ya da Risale", "capraz": "bilim + ilahiyat ya da Risale"}


def _gereken_hakem(veri: Veri, k: dict) -> str:
    yk, yh = veri.dugum[k["kaynak"]]["tur"] == "yasa", veri.dugum[k["hedef"]]["tur"] == "yasa"
    return GEREKEN_HAKEM["bilim" if yk and yh else "capraz" if yk != yh else "ilahiyat"]


def durum(veri: Veri) -> str:
    kartlar = sorted(veri.kartlar(), key=lambda d: (TUR_SIRASI.index(d["tur"]), (d["ad_tr"] or "").casefold()))
    notlar = {d["id"]: [" ".join(str(n).split()) for n in d["v"].get("dogrulama_notlari") or []] for d in kartlar}
    kavramli = {b["dugum"] for b in veri.kavram_bag if b["nereden"] == "kart"}
    gorselsiz = [d for d in kartlar if d["tur"] == "yasa" and not canli_var(d)]
    bekleyen_bag = [k for k in veri.kenar if not k["onayli"]]
    bekleyen_aday = sum(1 for a in veri.aday if a["durum"] == "bekliyor")
    acik = sum(len(v) for v in notlar.values())

    def bag(kid: str) -> str:
        return f'<a href="{e(kart_adresi(veri, kid))}">{e(veri.ad(kid))}</a>'

    sayilar = [(len(kartlar), "kart"), (sum(d["durum"] == "incelemede" for d in kartlar), "incelemede"),
               (sum(d["durum"] == "onayli" for d in kartlar), "onaylı"), (acik, "açık doğrulama notu"),
               (len(veri.kenar), "bağlantı"), (len(bekleyen_bag), "hakem bekleyen bağlantı"),
               (bekleyen_aday, "karar bekleyen aday"), (len(gorselsiz), "görseli eksik yasa")]
    sayi_html = "".join(f'<div class="sayi"><b>{n:,}</b><span>{e(a)}</span></div>' for n, a in sayilar)

    def hucre(n: int) -> str:
        return f'<td class="n{" sifir" if not n else ""}">{n}</td>'
    satirlar = []
    for tur in TUR_SIRASI:
        g = [d for d in kartlar if d["tur"] == tur]
        satirlar.append(f"<tr><td>{e(TUR_ADI[tur])}</td>" + hucre(len(g))
                        + "".join(hucre(sum(d["durum"] == s for d in g)) for s in ("taslak", "incelemede", "onayli"))
                        + hucre(sum(len(notlar[d["id"]]) for d in g)) + hucre(sum(d["id"] in kavramli for d in g)) + "</tr>")
    tablo = ('<table class="durum-tablo"><tr><th>Tür</th><th>Kart</th><th>Taslak</th><th>İncelemede</th><th>Onaylı</th>'
             f'<th>Açık not</th><th>Kavramı dolu</th></tr>{"".join(satirlar)}</table>')

    # Aynı not üç ya da daha çok kartta geçiyorsa tek bir iştir
    sayac = Counter(n for v in notlar.values() for n in set(v))
    tekrar = [n for n, s in sayac.most_common() if s >= 3]
    is_html = "".join(
        f'<tr><td>{e(n)}</td><td class="n">{sayac[n]}</td><td><details class="liste"><summary>kartlar</summary><ul>'
        + "".join(f"<li>{bag(kid)}</li>" for kid, v in notlar.items() if n in v) + "</ul></details></td></tr>"
        for n in tekrar)
    kalan = {kid: [n for n in v if n not in tekrar] for kid, v in notlar.items()}
    kart_notlari = []
    for tur in TUR_SIRASI:
        g = [(d, kalan[d["id"]]) for d in kartlar if d["tur"] == tur and kalan[d["id"]]]
        if not g:
            continue
        ic = "".join(f'<li>{bag(d["id"])} <span class="soluk">({e(d["sorumlu"] or "-")})</span><ul>'
                     + "".join(f"<li>{e(n)}</li>" for n in v) + "</ul></li>" for d, v in g)
        kart_notlari.append(f'<details class="liste"><summary>{e(TUR_ADI[tur])}: {sum(len(v) for _, v in g)} not, '
                            f'{len(g)} kart</summary><ul>{ic}</ul></details>')

    bag_html = "".join(
        f'<tr><td>{bag(k["kaynak"])} → {bag(k["hedef"])}</td><td>{e(k["tur"])}</td>'
        f'<td>{e(KURAN_ADI.get(k["kuran"], k["kuran"]))}</td><td>{e(k["guven"] or "-")}</td>'
        f'<td>{e(_gereken_hakem(veri, k))}</td><td class="n">{k["onay_sayisi"]}</td></tr>' for k in bekleyen_bag)
    olgusuz = [d for d in kartlar if d["tur"] != "yasa" and d["id"] not in {b["dugum"] for b in veri.olgu_bag}]
    # Bilime köprüsü olmayan Risale hakikatleri (Faz 2): olgusu hiç olmayan kart ya da olgusu olmayan veçhe.
    # Kartlarda boş olgu kutusu gösterilmediği için bu bilgi burada tutulur.
    olgusuz_hakikat = []
    for d in kartlar:
        if d["tur"] != "risale":
            continue
        katman = ortak.risale_katmanlari(d["v"])
        if katman and not any(o for _, _, _, o in katman):
            olgusuz_hakikat.append(bag(d["id"]))
        else:
            olgusuz_hakikat += [f'<a href="manevi.html#{e(d["id"])}--{e(vc["id"])}">{e(veri.ad(d["id"]))} › {e(vc["ad"])}</a>'
                                for vc, _, _, o in katman[1:] if not o]
    if veri.kenar:
        bag_bolumu = ('<p class="soluk">Yasa ile yasa dışı bir kart arasındaki bağlantı, biri bilimden biri ilahiyat ya da '
                      'Risale alanından iki hakem onayı olmadan onaylı sayılmaz (K-006).</p>'
                      '<table class="durum-tablo"><tr><th>Bağlantı</th><th>Tür</th><th>Kuran</th><th>Güven</th>'
                      f'<th>Gereken hakem</th><th>Onay</th></tr>{bag_html}</table>')
    else:
        bag_bolumu = ('<p class="soluk">Bağlantı aşaması henüz açılmadı (K-040): önce Maddi ve Manevi kartların inşası '
                      'tamamlanacak, sonra düğümler arasındaki bağlantılar kurulacak.</p>')
    kavramsiz = [d for d in kartlar if d["id"] not in kavramli]
    eksik = [f'<details class="liste"><summary>Canlı görseli olmayan yasa: {len(gorselsiz)}</summary><ul>'
             + "".join(f'<li>{bag(d["id"])}</li>' for d in gorselsiz) + "</ul></details>",
             f'<details class="liste"><summary><code>kavramlar</code> alanı boş kart: {len(kavramsiz)}</summary><ul>'
             + "".join(f'<li>{bag(d["id"])} <span class="soluk">({e(TUR_ADI[d["tur"]])})</span></li>' for d in kavramsiz)
             + "</ul></details>"]
    govde = f"""<h1>Durum</h1>
<p class="alt">Kartların, bağlantıların ve açık işlerin güncel durumu. Her birleştirmede kartlardan yeniden üretilir;
ayrıntı: <a href="{DOSYA_URL}notlar/sistem-incelemesi.md">sistem incelemesi</a>.</p>
<div class="sayilar">{sayi_html}</div>
<h2>Kartlar</h2>{tablo}
<h2>Tekrar eden işler</h2>
<p class="soluk">Aynı doğrulama notu üç ya da daha çok kartta geçiyorsa tek bir iş olarak burada.</p>
<table class="durum-tablo"><tr><th>İş</th><th>Kart</th><th></th></tr>{is_html}</table>
<h2>Kart başına kalan notlar</h2>{"".join(kart_notlari) or '<p class="soluk">Yok.</p>'}
<h2>Hakem bekleyen bağlantılar</h2>
{bag_bolumu}
<h2>Eksikler</h2>{"".join(eksik)}
<h2>Olgular</h2>
<p class="soluk"><a href="olgular.html">{len(veri.olgular())} olgu</a>, {len(veri.olgu_bag)} kart atfı ve {len(veri.olgu_yer)} kartsız
Risale yeri (K-049, K-051). Bilim kanadı yasa sırasını Olgular sayfasından seçebilir.</p>
<p class="soluk">Faz 2'ye hazırlık (K-051): özelliği yazılmamış atıf {sum(1 for b in veri.olgu_bag if not b["ozellik"])},
rolü yazılmamış atıf {sum(1 for b in veri.olgu_bag if not b["rol"])};
Esmâ'sı işlenmemiş atıf {sum(1 for b in veri.olgu_bag if not b["esma_notu"] and not any(a["dugum"] == b["dugum"] and a["olgu"] == b["olgu"] and a["vech"] == b["vech"] for a in veri.esma_atif))}
(K-053; <a href="esma.html">Esmâ</a>);
hiçbir katmanda ismi yazılmamış olgu {sum(1 for d in veri.olgular() if d["id"] not in {a["olgu"] for a in veri.esma_atif} | {c["olgu"] for c in veri.esma_cevsen if c["olgu"]})}
(Cevşen'de ismi yazılı olgu {len({c["olgu"] for c in veri.esma_cevsen if c["olgu"]})}, K-054).</p>
<details class="liste"><summary>Olgu atfı olmayan ayet, hadis ve Risale kartı: {len(olgusuz)}</summary><ul>
{"".join(f'<li>{bag(d["id"])} <span class="soluk">({e(TUR_ADI[d["tur"]])})</span></li>' for d in olgusuz)}</ul></details>
<details class="liste"><summary>Olgusu olmayan Risale hakikati (bütün kart ya da veçhe): {len(olgusuz_hakikat)}</summary>
<p class="soluk">Bu hakikatlerin henüz bilime köprüsü yok (K-067: olgu kartın şartı değildir). Kartlarda boş temsil ve olgu
kutusu gösterilmez; Faz 2'de olgudan yasaya bağ kurulurken bu liste kullanılır.</p><ul>
{"".join(f"<li>{x}</li>" for x in olgusuz_hakikat)}</ul></details>
<p><a href="adaylar.html">Keşif adayları</a>: {bekleyen_aday} aday karar bekliyor.</p>"""
    return sayfa(veri, "durum.html", "Durum", govde)


# --- Maddi: her yasa için ayrı sayfa, solda ağaç (K-030, K-031) --------------------

def bilim_agaci(veri: Veri, aktif: str | None) -> str:
    """Sol ağaç: alan (kartın ilk 'alan' etiketi) → yasa. Arama kutusu ağacı süzer."""
    gruplar: dict[str, list[dict]] = defaultdict(list)
    for d in veri.kartlar("yasa"):
        alanlar = ((d["v"].get("etiketler") or {}).get("alan") or ["diger"])
        gruplar[ETIKET.get(alanlar[0], alanlar[0])].append(d)
    dallar = []
    for alan in sorted(gruplar, key=lambda a: a.casefold()):
        secili = ' class="aktif"'
        ogeler = "".join(
            f'<li><a href="{e(bilim_dosyasi(d))}"{secili if d["id"] == aktif else ""} '
            f'data-ara="{e((d["ad_tr"] or "").lower())}">{e(d["ad_tr"] or d["id"])}</a></li>'
            for d in sorted(gruplar[alan], key=lambda d: (d["ad_tr"] or "").casefold()))
        dallar.append(f'<details open><summary>{e(alan)} <span>{len(gruplar[alan])}</span></summary><ul>{ogeler}</ul></details>')
    return (f'<aside class="agac">'
            f'<input type="search" id="agac-ara" placeholder="Yasa ara…" aria-label="Yasa ara">{"".join(dallar)}</aside>')


AGAC_BETIK = """<script>
(function(){var g=document.getElementById('agac-ara');if(!g)return;
g.addEventListener('input',function(){var q=g.value.toLowerCase().trim();
document.querySelectorAll('.agac details').forEach(function(d){var var_=0;
d.querySelectorAll('li').forEach(function(li){var a=li.querySelector('a');var gor=!q||a.dataset.ara.indexOf(q)>=0;
li.style.display=gor?'':'none';if(gor)var_++;});d.style.display=var_?'':'none';if(q)d.open=true;});});})();
</script>"""


def canli_var(d: dict) -> bool:
    return (ortak.CANLI_DIZINI / (Path(d["dosya"]).stem + ".js")).exists()


def bilim_sayfasi(veri: Veri, d: dict, onceki: dict | None, sonraki: dict | None) -> str:
    v, kid = d["v"], d["id"]
    et = v.get("etiketler") or {}
    rozet = [ETIKET.get(et.get("statu"), et.get("statu") or "")] + [ETIKET.get(a, a) for a in et.get("alan") or []] \
        + [ETIKET.get(o, o) for o in et.get("olcek") or []] + [DURUM_ADI.get(d["durum"], d["durum"] or "")]
    parca = [f'<h1>{e(d["ad_tr"] or kid)}</h1>', f'<p class="alt">{e(" ".join(v["oz"]["tr"].split()))}</p>',
             '<div class="kunye">' + "".join(f'<span class="rozet">{e(r)}</span>' for r in rozet if r) + "</div>"]
    son_ek = ""
    if canli_var(d):
        parca.append('<section class="canli-bolum"><div id="canli" class="canli"></div></section>')
        son_ek = (f'<script src="../canli/ortak.js"></script>\n'
                  f'<script src="../canli/{e(Path(d["dosya"]).stem)}.js"></script>\n')
    else:
        sim = v.get("simulasyon")
        parca.append('<section class="canli-bolum bos"><p>Bu yasa için canlı görsel henüz hazırlanmadı.'
                     + (f' Benzetim: <a href="{e(sim)}">{e(sim)}</a>' if sim and sim.startswith("http") else "")
                     + "</p></section>")
    den = v.get("denklem") or {}
    if den.get("latex"):
        parca.append(f'<h2>Denklem</h2><div class="denklem">\\[{e(den["latex"])}\\]</div>')
        if den.get("aciklama"):
            parca.append(f'<p class="soluk">{e(" ".join(den["aciklama"].split()))}</p>')
    if v.get("calisma_prensibi"):
        parca.append(f'<h2>Nasıl çalışır?</h2><p>{e(" ".join(v["calisma_prensibi"].split()))}</p>')
    if v.get("kullanim"):
        parca.append("<h2>Nerede kullanılır?</h2><ul>" + "".join(f"<li>{e(str(x))}</li>" for x in v["kullanim"]) + "</ul>")
    if v.get("gecerlilik"):
        parca.append(f'<h2>Sınırları</h2><p>{e(" ".join(v["gecerlilik"].split()))}</p>')
    k = v.get("kesif") or {}
    if k:
        parca.append(f'<h2>Keşif</h2><p><b>{e(", ".join(k.get("kim") or []))}</b> ({e(str(k.get("yil", "")))})'
                     + (f'. {e(" ".join(str(k.get("nasil", "")).split()))}' if k.get("nasil") else "") + "</p>")
    baglar = kart_bagları(veri, kid).replace('href="maddi/', 'href="').replace('href="manevi.html', 'href="../manevi.html')
    if baglar:
        parca.append(f"<h2>Bağlantılar</h2>{baglar}")
    kavramlar = sorted({b["kavram"] for b in veri.kavram_bag if b["dugum"] == kid})
    if kavramlar:
        parca.append('<div class="etiketler">' + "".join(f"<span>{e(veri.ad(x))}</span>" for x in kavramlar) + "</div>")
    tn = v.get("tefekkur_notu") or {}
    if tn.get("metin"):
        parca.append(f'<aside class="mana"><b>Mana katmanı</b> <span class="soluk">(ekip notu, {e(DURUM_ADI.get(tn.get("durum"), tn.get("durum") or ""))})</span>'
                     f'<p>{e(" ".join(tn["metin"].split()))}</p></aside>')
    notlar = v.get("dogrulama_notlari") or []
    parca.append(f'<p class="soluk">Kaynaklar: {e(", ".join(v.get("kaynaklar") or []))} · '
                 f'<a href="{DOSYA_URL}{e(d["dosya"])}">kart dosyası</a>'
                 + (f' · açık doğrulama notu: {len(notlar)}' if notlar else "") + "</p>")
    gez = '<nav class="sayfa-gez">' + (f'<a href="{e(bilim_dosyasi(onceki))}">← {e(onceki["ad_tr"])}</a>' if onceki else "<span></span>") \
        + (f'<a href="{e(bilim_dosyasi(sonraki))}">{e(sonraki["ad_tr"])} →</a>' if sonraki else "") + "</nav>"
    govde = f'<div class="bilim">{bilim_agaci(veri, kid)}<article class="yasa">{"".join(parca)}{gez}</article></div>'
    mathjax = '\n<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>'
    return sayfa(veri, f"maddi/{bilim_dosyasi(d)}", d["ad_tr"] or kid, govde, bas_ek=mathjax,
                 son_ek=son_ek + AGAC_BETIK, kok="../")


def bilim_dizini(veri: Veri) -> str:
    kartlar = sorted(veri.kartlar("yasa"), key=lambda d: (d["ad_tr"] or "").casefold())
    kutular = "".join(
        f'<a class="kutu" href="{e(bilim_dosyasi(d))}"><h3>{e(d["ad_tr"] or d["id"])}</h3>'
        f'<p>{e(" ".join(d["v"]["oz"]["tr"].split()))}</p>'
        f'<p class="soluk">{e(", ".join(ETIKET.get(a, a) for a in (d["v"].get("etiketler") or {}).get("alan") or []))}'
        f'{" · ▶ canlı görsel" if canli_var(d) else ""}</p></a>' for d in kartlar)
    # Bilim alanı → Risale'nin adını andığı fen → isimler (K-061)
    fen_isim = defaultdict(list)
    for x in veri.esma_fen:
        if x["esma"] not in fen_isim[x["fen"]]:
            fen_isim[x["fen"]].append(x["esma"])
    alan_fen = defaultdict(list)
    for x in veri.fen_alan:
        alan_fen[x["alan"]].append(x["fen"])
    olgu_alanlari = sorted({a for d in veri.olgular() for a in d["v"].get("alan") or []}, key=lambda a: ETIKET.get(a, a).casefold())
    satirlar = "".join(
        f'<li><b>{e(ETIKET.get(a, a))}</b>: ' + ("; ".join(
            f'{e(fen)} (' + ", ".join(f'<a class="isim" href="../esma.html#{e(i)}">{e(veri.ad(i))}</a>' for i in fen_isim[fen]) + ")"
            for fen in alan_fen[a]) if alan_fen[a] else '<span class="soluk">Risale\'de adı anılan bir fen yok</span>') + "</li>"
        for a in olgu_alanlari)
    fenler = f'<section class="fen-alan"><h2>Bilim alanları ve Risale\'nin fenleri</h2><ul class="kaynak">{satirlar}</ul></section>'
    govde = f"""<div class="bilim">{bilim_agaci(veri, None)}<article class="yasa">
{fenler}<div class="kutular">{kutular}</div></article></div>"""
    return sayfa(veri, "maddi/index.html", "Maddi", govde, son_ek=AGAC_BETIK, kok="../")


def main() -> int:
    ortak.utf8_cikti()
    ap = argparse.ArgumentParser(description="Web sitesini üretir (ciktilar/*.html).")
    ap.add_argument("--vt", type=Path, default=ortak.KOK / "ciktilar" / "nizam.db")
    ap.add_argument("--cikti", type=Path, default=None, help="Varsayılan: veritabanının klasörü")
    args = ap.parse_args()
    if not args.vt.exists():
        print(f"✗ {args.vt} yok; önce: python araclar/vt_derle.py")
        return 1
    dizin = args.cikti or args.vt.parent
    dizin.mkdir(parents=True, exist_ok=True)
    veri = Veri(args.vt)
    (dizin / "site.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    for ad, uret in (("index.html", ana_sayfa), ("esma.html", esma_sayfasi), ("maksad.html", maksad_sayfasi), ("manevi.html", katalog),
                     ("olgular.html", olgular_sayfasi), ("harita.html", harita),
                     ("veritabani.html", veritabani), ("durum.html", durum)):
        (dizin / ad).write_text(uret(veri), encoding="utf-8")
    (dizin / "adaylar.html").write_text(adaylar(veri, dizin), encoding="utf-8")
    # Maddi: dizin + her yasa için sayfa; canlı görseller
    (dizin / "maddi").mkdir(exist_ok=True)
    (dizin / "maddi" / "index.html").write_text(bilim_dizini(veri), encoding="utf-8")
    yasalar = sorted(veri.kartlar("yasa"), key=lambda d: (d["ad_tr"] or "").casefold())
    for i, d in enumerate(yasalar):
        (dizin / "maddi" / bilim_dosyasi(d)).write_text(
            bilim_sayfasi(veri, d, yasalar[i - 1] if i else None, yasalar[i + 1] if i + 1 < len(yasalar) else None),
            encoding="utf-8")
    (dizin / "canli").mkdir(exist_ok=True)
    for js in ortak.CANLI_DIZINI.glob("*.js"):
        (dizin / "canli" / js.name).write_bytes(js.read_bytes())
    canli = sum(1 for d in yasalar if canli_var(d))
    print(f"✓ Site → {dizin}: index, esma, maksad, manevi, olgular, maddi/ ({len(yasalar)} yasa, {canli} canlı görsel), harita, adaylar, durum, veritabani")
    return 0


if __name__ == "__main__":
    sys.exit(main())
