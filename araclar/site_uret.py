#!/usr/bin/env python3
"""Web sitesini üretir (K-028): ciktilar/ altında

    index.html        ana sayfa: proje, sayılar, bütün bölümlere bağlantılar
    katalog.html      bütün kartlar (ayetler Arapça ve Diyanet mealiyle, vurgular aynı renkte)
    harita.html       ilişki haritası: kartlar, kavramlar, bağlantılar ve keşif adayları
    adaylar.html      keşif adayları (+ adaylar.csv)
    veritabani.html   veritabanı: indirme, korpuslar ve lisansları, tablolar, örnek sorgular
    site.css          ortak stil

Slaytlar (slaytlar.html) Quarto ile ayrıca derlenir. Veri ciktilar/nizam.db'den okunur; önce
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

# GitHub'da derlenirken deponun güncel adı ortamdan gelir (depo yeniden adlandırılırsa bağlantılar bozulmasın)
DEPO = "https://github.com/" + os.environ.get("GITHUB_REPOSITORY", "mfatihtalu/sanattaki-intizam")
DOSYA_URL = DEPO + "/blob/main/"
SAYFALAR = [("index.html", "Ana sayfa"), ("slaytlar.html", "Slaytlar"), ("katalog.html", "Katalog"),
            ("harita.html", "İlişki haritası"), ("adaylar.html", "Keşif adayları"), ("veritabani.html", "Veritabanı")]
TUR_ADI = {"ayet": "Kur'an", "mucize": "Mucizeler", "risale": "Risale-i Nur", "yasa": "Bilim", "kavram": "Kavram"}
TUR_SIRASI = ("ayet", "mucize", "risale", "yasa")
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
        return [d for d in self.dugum.values() if d["tur"] != "kavram" and (tur is None or d["tur"] == tur)]

    def ad(self, kid: str) -> str:
        d = self.dugum.get(kid)
        return (d["ad_tr"] if d else None) or kid


# --- Ortak sayfa iskeleti -------------------------------------------------------

def sayfa(veri: Veri, dosya: str, baslik: str, govde: str, bas_ek: str = "", son_ek: str = "") -> str:
    aktif = ' class="aktif"'
    nav = "".join(f'<a href="{d}"{aktif if d == dosya else ""}>{e(a)}</a>' for d, a in SAYFALAR)
    git = veri.meta.get("git") or ""
    surum = f'<a href="{DEPO}/commit/{e(git)}">{e(git[:7])}</a>' if git else ""
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)} · Sanattaki İntizam</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/amiri@5/400.css">
<link rel="stylesheet" href="site.css">{bas_ek}
</head><body>
<header class="ust"><a class="marka" href="index.html">Sanattaki İntizam</a><nav>{nav}
<a href="{DEPO}" class="dis">GitHub ↗</a></nav></header>
<main>{govde}</main>
<footer>Derleme: {e((veri.meta.get("derleme") or "")[:16].replace("T", " "))} UTC {("· sürüm " + surum) if surum else ""}
· Kur'an metni: quran.ai ve <a href="https://tanzil.net">Tanzil Project</a> · Meal: Diyanet İşleri Başkanlığı
· Risale-i Nur: e-Risale · Hadis: sunnah.com · <b>Kartlar taslaktır; hakem incelemesinden geçmemiştir.</b></footer>
{son_ek}</body></html>
"""


CSS = """
:root { --zemin:#fbf8f1; --kagit:#fffdf8; --cizgi:#e5dcc8; --metin:#25221c; --soluk:#6b7280; --vurgu:#6b5d3f;
  --ayet:#24804f; --mucize:#c27803; --risale:#6d28d9; --yasa:#2563c9; --kavram:#8a8a8a; }
* { box-sizing: border-box; }
body { margin:0; background:var(--zemin); color:var(--metin); font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif; }
a { color:#1f5fbf; } a:hover { text-decoration:underline; }
header.ust { position:sticky; top:0; z-index:10; display:flex; flex-wrap:wrap; gap:.4rem 1.2rem; align-items:center;
  padding:.6rem 1.4rem; background:#f4eddc; border-bottom:1px solid var(--cizgi); }
header.ust .marka { font-weight:700; font-size:1.1rem; color:var(--vurgu); text-decoration:none; }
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
.sayi b { display:block; font-size:1.7rem; line-height:1.1; } .sayi span { color:var(--soluk); font-size:.85rem; }
.cerceve { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:.7rem; }
.cerceve div { background:var(--kagit); border-left:4px solid; padding:.6rem .8rem; border-radius:4px; font-size:.93rem; }
.c-ayet { border-color:var(--ayet)!important; } .c-mucize { border-color:var(--mucize)!important; }
.c-risale { border-color:var(--risale)!important; } .c-yasa { border-color:var(--yasa)!important; }
.suzgec { position:sticky; top:52px; z-index:5; display:flex; flex-wrap:wrap; gap:.5rem; align-items:center; padding:.6rem 0; background:var(--zemin); }
.suzgec input { flex:1 1 240px; padding:.45rem .7rem; border:1px solid var(--cizgi); border-radius:6px; font:inherit; background:#fff; }
.suzgec button { padding:.35rem .8rem; border:1px solid var(--cizgi); border-radius:999px; background:#fff; cursor:pointer; font:inherit; font-size:.9rem; }
.suzgec button.secili { background:var(--vurgu); color:#fff; border-color:var(--vurgu); }
.kart { background:var(--kagit); border:1px solid var(--cizgi); border-left:5px solid var(--kavram); border-radius:8px;
  padding:1rem 1.2rem; margin:1rem 0; scroll-margin-top:110px; }
.kart.t-ayet { border-left-color:var(--ayet); } .kart.t-mucize { border-left-color:var(--mucize); }
.kart.t-risale { border-left-color:var(--risale); } .kart.t-yasa { border-left-color:var(--yasa); }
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
    ay = v["ayetler"]
    aralik = str(ay["baslangic"]) if ay["baslangic"] == ay["bitis"] else f"{ay['baslangic']}-{ay['bitis']}"
    return f"{v['sure']['ad']} {v['sure']['numara']}:{aralik}"


def ayet_grubu(v: dict) -> str:
    konu = set(v.get("konu") or [])
    for g, ad in (("kasem", "Üzerine yemin edilenler"), ("tefekkür", "Hiç düşünmezler mi?"),
                  ("akıl", "Hiç akletmezler mi?"), ("nazar", "Hiç bakmazlar mı?")):
        if g in konu:
            return ad
    return "Diğer"


# --- Katalog -----------------------------------------------------------------------

def kart_bagları(veri: Veri, kid: str) -> str:
    satirlar = []
    for k in veri.kenar:
        if kid not in (k["kaynak"], k["hedef"]):
            continue
        diger = k["hedef"] if k["kaynak"] == kid else k["kaynak"]
        yon = "→" if k["kaynak"] == kid else "←"
        satirlar.append(f'<li>{yon} <b>{e(k["tur"])}</b> <a href="#{e(diger)}">{e(veri.ad(diger))}</a> '
                        f'<span class="soluk">({e(KURAN_ADI.get(k["kuran"], k["kuran"]))}, güven: {e(k["guven"] or "-")}, '
                        f'{"hakem onaylı" if k["onayli"] else "hakem bekliyor"})</span></li>')
    return f'<ul class="baglar">{"".join(satirlar)}</ul>' if satirlar else ""


def kart_html(veri: Veri, d: dict) -> str:
    v, kid, tur = d["v"], d["id"], d["tur"]
    kavramlar = sorted({b["kavram"] for b in veri.kavram_bag if b["dugum"] == kid})
    etiket = "".join(f"<span>{e(veri.ad(k))}</span>" for k in kavramlar)
    govde = []
    if tur == "ayet":
        govde.append(arapca_html(v, veri.kuran))
        meal = ortak.kart_meali(v, veri.meal)
        if meal:
            govde.append(f'<p class="meal">{meal_html(meal, v.get("vurgu"))} <span class="soluk">({e(ayet_etiketi(v))})</span></p>')
        govde.append(f'<p class="oz soluk">{e(v["oz"]["tr"])}</p>')
    elif tur == "yasa":
        govde.append(f'<p class="oz">{e(v["oz"]["tr"])}</p>')
        if (v.get("denklem") or {}).get("latex"):
            govde.append(f'<div class="denklem">\\[{e(v["denklem"]["latex"])}\\]</div>')
        if v.get("kullanim"):
            govde.append("<p><b>Kullanım:</b> " + ", ".join(e(str(x)) for x in v["kullanim"]) + "</p>")
        if v.get("gecerlilik"):
            govde.append(f'<p class="soluk"><b>Sınır:</b> {e(" ".join(str(v["gecerlilik"]).split()))}</p>')
    elif tur == "mucize":
        govde.append(f'<p class="oz">{e(v["oz"]["tr"])}</p>')
        u = v.get("ufuk") or {}
        govde.append(f'<p><b>Teknoloji ufku: {e(u.get("alan", ""))}</b> <span class="soluk">({e(KURAN_ADI.get(u.get("dayanak"), u.get("dayanak") or ""))})</span><br>'
                     f'{e(" ".join(str(u.get("aciklama", "")).split()))}</p>')
        if u.get("alinti"):
            govde.append(f'<blockquote>{e(u["alinti"])}<br><span class="soluk">e-Risale</span></blockquote>')
        atif = ", ".join(f'{a["sure"]}:{a["ayet"]}' for a in v.get("kuran_atiflari") or [])
        if atif:
            govde.append(f'<p class="soluk">Kur\'an atıfları: {e(atif)}</p>')
    elif tur == "risale":
        govde.append(f'<p class="oz">{e(v["oz"]["tr"])}</p>')
        if v.get("orijinal_ifade"):
            yer = v.get("yer") or {}
            govde.append(f'<blockquote>{e(" ".join(v["orijinal_ifade"].split()))}<br>'
                         f'<span class="soluk">{e(yer.get("eser", ""))} › {e(yer.get("bolum", ""))} (e-Risale)</span></blockquote>')
        for alan, ad in (("temsil", "Temsil"), ("hakikat", "Hakikat")):
            if (v.get(alan) or {}).get("aciklama"):
                govde.append(f'<p><b>{ad}:</b> {e(" ".join(v[alan]["aciklama"].split()))}</p>')
    durum = DURUM_ADI.get(d["durum"], d["durum"] or "")
    ara = " ".join([d["ad_tr"] or "", d["oz_tr"] or "", kid, ayet_etiketi(v) if tur == "ayet" else ""]).lower()
    return (f'<article class="kart t-{tur}" id="{e(kid)}" data-tur="{tur}" data-ara="{e(ara)}">'
            f'<h3>{e(d["ad_tr"] or kid)}</h3>'
            f'<div class="kunye"><span class="rozet">{e(TUR_ADI[tur])}</span><span class="rozet">{e(durum)}</span>'
            f'{e(ayet_etiketi(v)) + " · " if tur == "ayet" else ""}<a href="{DOSYA_URL}{e(d["dosya"])}">kart dosyası</a></div>'
            + "".join(govde)
            + (f'<div class="etiketler">{etiket}</div>' if etiket else "")
            + kart_bagları(veri, kid) + "</article>")


def katalog(veri: Veri) -> str:
    bolumler = []
    for tur in TUR_SIRASI:
        kartlar = veri.kartlar(tur)
        if not kartlar:
            continue
        if tur == "ayet":
            gruplar = defaultdict(list)
            for d in kartlar:
                gruplar[ayet_grubu(d["v"])].append(d)
            ic = ""
            for g in ("Hiç bakmazlar mı?", "Hiç düşünmezler mi?", "Hiç akletmezler mi?", "Üzerine yemin edilenler", "Diğer"):
                if gruplar.get(g):
                    sirali = sorted(gruplar[g], key=lambda d: (d["v"]["sure"]["numara"], d["v"]["ayetler"]["baslangic"]))
                    ic += f'<h3 class="grup">{e(g)} ({len(sirali)})</h3>' + "".join(kart_html(veri, d) for d in sirali)
        else:
            ic = "".join(kart_html(veri, d) for d in sorted(kartlar, key=lambda d: d["ad_tr"] or ""))
        bolumler.append(f'<section data-bolum="{tur}"><h2>{e(TUR_ADI[tur])} ({len(kartlar)})</h2>{ic}</section>')
    dugmeler = '<button class="secili" data-tur="">Hepsi</button>' + "".join(
        f'<button data-tur="{t}">{e(TUR_ADI[t])}</button>' for t in TUR_SIRASI)
    govde = f"""<h1>Katalog</h1>
<p class="alt">Bütün kartlar. Ayetlerde yemin edilen veya bakılması istenen şeyler, Arapça metinde ve Diyanet
mealinde aynı renkle gösterilir.</p>
<div class="suzgec"><input id="ara" type="search" placeholder="Ara: ad, öz, sure…">{dugmeler}</div>
{''.join(bolumler)}"""
    betik = """<script>
(function(){var tur='',ara=document.getElementById('ara');
function suz(){var q=ara.value.toLowerCase().trim();
document.querySelectorAll('article.kart').forEach(function(k){
var g=(!tur||k.dataset.tur===tur)&&(!q||k.dataset.ara.indexOf(q)>=0);k.style.display=g?'':'none';});
document.querySelectorAll('section[data-bolum]').forEach(function(s){
s.style.display=s.querySelector('article.kart:not([style*="none"])')?'':'none';});}
ara.addEventListener('input',suz);
document.querySelectorAll('.suzgec button').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('.suzgec button').forEach(function(x){x.classList.remove('secili');});
b.classList.add('secili');tur=b.dataset.tur;suz();});});})();
</script>"""
    mathjax = '\n<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>'
    return sayfa(veri, "katalog.html", "Katalog", govde, bas_ek=mathjax, son_ek=betik)


# --- İlişki haritası ------------------------------------------------------------------

RENK = {"ayet": "#24804f", "mucize": "#c27803", "risale": "#6d28d9", "yasa": "#2563c9", "kavram": "#9a9a9a"}


def harita(veri: Veri) -> str:
    dugumler, kenarlar = [], []
    kavram_kullanim = Counter(b["kavram"] for b in veri.kavram_bag)
    for d in veri.dugum.values():
        if d["tur"] == "kavram" and not kavram_kullanim.get(d["id"]):
            continue
        etiket = d["ad_tr"] or d["id"]
        if d["tur"] == "ayet":
            etiket = ayet_etiketi(d["v"])
        dugumler.append({"id": d["id"], "label": etiket, "group": d["tur"], "title": f'{TUR_ADI[d["tur"]]}: {d["ad_tr"] or d["id"]}',
                         "color": RENK[d["tur"]], "shape": "dot", "size": 9 if d["tur"] == "kavram" else 16,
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
    for a in veri.aday:
        if a["durum"] != "bekliyor":
            continue
        kenarlar.append({"from": a["a"], "to": a["b"], "katman": "aday", "dashes": [4, 6], "width": 1.4,
                         "label": a["tur_onerisi"] or "", "color": {"color": "#d98c1f"}, "font": {"size": 10, "color": "#b06f10"},
                         "title": f'aday · {a["yontem"]} · skor {a["skor"]:.2f}'})
    lejant = "".join(f'<span><i style="background:{RENK[t]}"></i>{e(TUR_ADI[t])}</span>' for t in (*TUR_SIRASI, "kavram"))
    govde = f"""<h1>İlişki haritası</h1>
<p class="alt">Kartlar, kavramlar ve aralarındaki ilişkiler. Düğüme tıklayınca adı, çift tıklayınca katalogdaki kartı açılır.
Düz çizgi: metnin kurduğu bağlantı · kesik çizgi: ekip yorumu · turuncu kesik: incelenmemiş keşif adayı · ince gri: kavram bağı.</p>
<div class="suzgec"><label><input type="checkbox" id="k-kavram" checked> Kavram bağları</label>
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
function suz(){{var kv=document.getElementById('k-kavram').checked, ad=document.getElementById('k-aday').checked;
kenarlar.forEach(function(k){{var gizli=(k.katman==='kavram'&&!kv)||(k.katman==='aday'&&!ad);
if(k.hidden!==gizli)kenarlar.update({{id:k.id,hidden:gizli}});}});}}
document.getElementById('k-kavram').addEventListener('change',suz);
document.getElementById('k-aday').addEventListener('change',suz);
var ag=new vis.Network(document.getElementById('harita'),{{nodes:dugumler,edges:kenarlar}},
{{physics:{{solver:'forceAtlas2Based',forceAtlas2Based:{{gravitationalConstant:-45,springLength:110}},stabilization:{{iterations:300}}}},
interaction:{{hover:true,tooltipDelay:120}},edges:{{smooth:{{type:'continuous'}}}}}});
var secim=document.getElementById('secim');
ag.on('click',function(p){{if(!p.nodes.length)return;var d=dugumler.get(p.nodes[0]);
var kavram=String(d.id).indexOf('kavram.')===0;
secim.innerHTML='<b>'+d.title.replace(/</g,'&lt;')+'</b>'+(kavram?'':' · <a href="katalog.html#'+encodeURIComponent(d.id)+'">katalogda aç</a>');}});
ag.on('doubleClick',function(p){{if(p.nodes.length&&String(p.nodes[0]).indexOf('kavram.')!==0)location.href='katalog.html#'+p.nodes[0];}});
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
        return f'<a href="katalog.html#{e(kid)}">{e(veri.ad(kid))}</a><br><span class="soluk">{e(kid)}</span>'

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
                           + (" <i>yalnız kaynak metinle</i>" if t.get("yalniz_kaynak_metin") else "") for t in a["turler_v"])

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
    bekleyen = sum(1 for a in veri.aday if a["durum"] == "bekliyor")
    tanzil = next((k["satir_sayisi"] for k in veri.korpus if k["ad"] == "tanzil-uthmani"), 0)
    sayilar = [(say["ayet"], "ayet kartı"), (say["mucize"], "mucize kartı"), (say["risale"], "Risale kartı"),
               (say["yasa"], "bilimsel yasa"), (say["kavram"], "kavram"), (len(veri.kenar), "bağlantı"),
               (bekleyen, "keşif adayı (bekleyen)"), (tanzil, "ayet (Kur'an tam metni)")]
    sayi_html = "".join(f'<div class="sayi"><b>{n:,}</b><span>{e(a)}</span></div>' for n, a in sayilar)
    kutular = [
        ("slaytlar.html", "Slaytlar", "Kartların sunumu: ayetler (Arapça ve Diyanet meali, vurgular aynı renkte), mucizeler, Risale, bilim."),
        ("katalog.html", "Katalog", "Bütün kartlar tek sayfada; türe göre süzme ve arama."),
        ("harita.html", "İlişki haritası", "Kartlar, kavramlar, bağlantılar ve keşif adayları etkileşimli bir çizgede."),
        ("adaylar.html", "Keşif adayları", "Yöntemlerin önerdiği, insan incelemesi bekleyen ilişkiler ve yöntemlerin isabeti."),
        ("veritabani.html", "Veritabanı", "nizam.db (SQLite): indirme, korpuslar ve lisansları, tablolar, örnek sorgular."),
        (f"{DEPO}/blob/main/notlar/karar-gunlugu.md", "Karar günlüğü ↗", "Bütün kararlar ve gerekçeleri (K-001 …)."),
        (f"{DEPO}/blob/main/notlar/mimari.md", "Veri mimarisi ↗", "Katmanlar, kimlikler, korpuslar, keşif döngüsü."),
        (DEPO, "GitHub deposu ↗", "Kartların YAML dosyaları, araçlar, şemalar ve birleştirme istekleri."),
    ]
    kutu_html = "".join(f'<a class="kutu" href="{e(h)}"><h3>{e(b)}</h3><p>{e(a)}</p></a>' for h, b, a in kutular)
    govde = f"""<h1>Sanattaki İntizam</h1>
<p class="alt">Bilimsel yasalar, Kur'anî hakikatler, peygamber mucizeleri ve Risale-i Nur'daki kanunlar:
her biri kendi ölçütüyle derlenen ve türü belli bağlantılarla birbirine bağlanan bir bilgi çizgesi.</p>
<div class="sayilar">{sayi_html}</div>
<div class="kutular">{kutu_html}</div>
<h2>Çerçeve: iki kitap</h2>
<p>Kâinat ve Kur'an aynı Zât'ın eserleridir: kâinat kudretinin, Kur'an kelâmının eseri. Biri diğerini tefsir eder.</p>
<div class="cerceve">
<div class="c-yasa"><b>Bilimsel yasa</b><br>Şeriat-ı fıtriyenin bilimce keşfedilmiş maddeleri · ölçüt: deney, matematik, orijinal kaynak</div>
<div class="c-ayet"><b>Ayet</b><br>Kelâm; kâinata bakmaya davet eder · ölçüt: tefsir usulü</div>
<div class="c-mucize"><b>Mucize</b><br>Hârik-ı âdet; her biri bir teknoloji ufku · esas: Kur'an, 19. Mektup, 20. Söz</div>
<div class="c-risale"><b>Risale kanunu</b><br>Köprü: fiziksel temsille hakikati anlatır · ölçüt: eser, bölüm, baskı</div>
</div>"""
    return sayfa(veri, "index.html", "Ana sayfa", govde)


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
    for ad, uret in (("index.html", ana_sayfa), ("katalog.html", katalog), ("harita.html", harita),
                     ("veritabani.html", veritabani)):
        (dizin / ad).write_text(uret(veri), encoding="utf-8")
    (dizin / "adaylar.html").write_text(adaylar(veri, dizin), encoding="utf-8")
    print(f"✓ Site: {', '.join(['index.html', 'katalog.html', 'harita.html', 'adaylar.html', 'veritabani.html'])} → {dizin}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
