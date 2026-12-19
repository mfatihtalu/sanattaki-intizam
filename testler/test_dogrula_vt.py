"""Doğrulayıcının yeni kuralları (kavram, aday) ve veritabanı derlemesi."""
from __future__ import annotations

import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from yardimci import KOK, gecici_depo, ozetsiz_kayit, sentetik_tanzil

import dogrula
import ortak
import yaml


def _ekle(yol: Path, metin: str) -> None:
    yol.write_text(yol.read_text(encoding="utf-8") + metin, encoding="utf-8")


class DogrulaTesti(unittest.TestCase):
    def test_depo_temiz(self):
        self.assertEqual(dogrula.dogrula().hatalar, [])

    def test_canli_gorsel_eksik_ve_sahipsiz(self):
        # K-030, K-037: görseli olmayan yasa kartı ve kartı olmayan görsel uyarı verir
        def boz(k):
            (k / "gorseller/canli/larmor.js").rename(k / "gorseller/canli/boyle-bir-yasa-yok.js")
        with gecici_depo(boz):
            uyarilar = dogrula.dogrula().uyarilar
        self.assertTrue(any(u.startswith("yasa.larmor: canlı görsel yok") for u in uyarilar), uyarilar)
        self.assertTrue(any("boyle-bir-yasa-yok.js" in u for u in uyarilar), uyarilar)

    def test_bilinmeyen_kavram(self):
        with gecici_depo(lambda k: _ekle(k / "kartlar/yasa/larmor.yaml", "\nkavramlar: [boyle-bir-kavram-yok]\n")):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("boyle-bir-kavram-yok" in h for h in hatalar), hatalar)

    def test_kavram_esleme_degeri(self):
        ek = ("\n  - id: deneme\n    ad: {tr: Deneme}\n    eslesme: {yasa.kalip: [boyle_kalip_yok]}\n"
              "    durum: taslak\n")
        with gecici_depo(lambda k: _ekle(k / "kavramlar/kaliplar.yaml", ek)):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("boyle_kalip_yok" in h for h in hatalar), hatalar)

    def test_hakikat_parcalari_metinde_olmali(self):
        # K-032, K-065: hakikatin sayılan parçaları metinden birebir ve sırayla
        def bozuk(k):
            yol = k / "kartlar/risale/tohumlardaki-intizam.yaml"
            t = yol.read_text(encoding="utf-8").replace('- "kemâl-i intizam"', '- "metinde olmayan söz"')
            yol.write_text(t, encoding="utf-8")
        with gecici_depo(bozuk):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("tohumlardaki-intizam" in h and "parçası" in h and "birebir" in h for h in hatalar), hatalar)

    def test_hadis_vecheleri(self):
        # K-038, K-047: hadis tema kartının veçheleri şemaya uyar; kimlikler tekil, her veçhenin en az bir yeri var
        self.assertEqual(dogrula.dogrula().hatalar, [])
        def bozuk(k):
            yol = k / "kartlar/hadis/agaclar.yaml"
            t = yol.read_text(encoding="utf-8").replace("- id: emre-uyup-hareket-etmesi", "- id: konusmasi")
            yol.write_text(t, encoding="utf-8")
        with gecici_depo(bozuk):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("konusmasi" in h and "tekrarlanmış" in h for h in hatalar), hatalar)
        def yersiz(k):
            yol = k / "kartlar/hadis/agaclar.yaml"
            t = yol.read_text(encoding="utf-8")
            i = t.index("    yerler:\n", t.index("- id: konusmasi"))
            j = t.index("kavramlar:", i)
            yol.write_text(t[:i] + "    yerler: []\n\n" + t[j:], encoding="utf-8")
        with gecici_depo(yersiz):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("agaclar" in h for h in hatalar), hatalar)

    def test_derleme_ayet_karti(self):
        # K-047: derleme kartı (Mucizeler) ayetlerini veçhelerinde taşır; kendi aralığı olmaz,
        # vurgular veçhenin ayetlerinde denetlenir, incelemeden önce her veçhenin Risale notu dolu olmalı
        kart = next(k for k in dogrula.dogrula().kartlar if k.id == "ayet.mucizeler")
        self.assertTrue(ortak.derleme_mi(kart.veri))
        self.assertIn((34, 12), [c for p in ortak.ayet_parcalari(kart.veri) for c in ortak.parca_ayetleri(p)])
        yol = "kartlar/ayet/mucizeler.yaml"
        def aralikli(k):
            p = k / yol
            p.write_text(p.read_text(encoding="utf-8").replace("konu: [peygamberler]",
                         "konu: [peygamberler]\nsure: {numara: 34, ad: Sebe}"), encoding="utf-8")
        def yanlis_vurgu(k):
            p = k / yol
            p.write_text(p.read_text(encoding="utf-8").replace("'34:12:1-6'", "'34:13:1'"), encoding="utf-8")
        def notsuz(k):
            p = k / yol
            t = p.read_text(encoding="utf-8").replace("durum: taslak", "durum: incelemede")
            i = t.index("        not: >-"); j = t.index("        metin_id:", i)
            p.write_text(t[:i] + "        not: null\n" + t[j:], encoding="utf-8")
        for bozuk, beklenen in ((aralikli, "mucizeler"), (yanlis_vurgu, "34:13:1"), (notsuz, "suleyman-ruzgar")):
            with gecici_depo(bozuk):
                hatalar = dogrula.dogrula().hatalar
            self.assertTrue(any(beklenen in h for h in hatalar), (bozuk.__name__, hatalar))

    def test_olgular(self):
        # K-049: olgu atıfları sözlükte olmalı; ayetteki kelimeler kartın ayetlerinde; kullanılmayan olgu uyarı
        r = dogrula.dogrula()
        self.assertTrue(r.olgular and not any("olgu" in u for u in r.uyarilar), r.uyarilar)
        def bilinmeyen(k):
            p = k / "kartlar/ayet/kaf.6.yaml"
            p.write_text(p.read_text(encoding="utf-8").replace("{olgu: gok,", "{olgu: boyle-olgu-yok,"), encoding="utf-8")
        def disarida(k):
            p = k / "kartlar/ayet/kaf.6.yaml"
            p.write_text(p.read_text(encoding="utf-8").replace("'50:6:4-5']", "'50:7:1']"), encoding="utf-8")
        def kullanilmayan(k):
            p = k / "olgular/olgular.yaml"
            p.write_text(p.read_text(encoding="utf-8") + "\n  - id: deneme-olgu\n    ad: {tr: Deneme, en: Test}\n"
                         "    tanim: Deneme.\n    alan: [mekanik]\n    durum: taslak\n", encoding="utf-8")
        with gecici_depo(bilinmeyen):
            self.assertTrue(any("boyle-olgu-yok" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(disarida):
            self.assertTrue(any("50:7:1" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(kullanilmayan):
            r = dogrula.dogrula()
            self.assertEqual(r.hatalar, [])
            self.assertTrue(any("deneme-olgu" in u for u in r.uyarilar), r.uyarilar)

    def test_olgu_yerleri_ve_rol(self):
        # K-051: kartsız Risale yeri olguyu "kullanılmış" yapar; yer bölüm, cümle kimliği ve özellik ister;
        # aynı yer iki kez yazılmaz; bütün olguları örnek olan Risale kartı uyarı almaz (K-067)
        yer = ('    yerler:\n      - {bolum: "Sözler › Deneme", metin_id: sozler/7/c073, ozellik: "Görüntü yenilenir.",'
               ' esma_notu: isim bağlamda anılmıyor}\n')
        def yerli(k):
            p = k / "olgular/olgular.yaml"
            p.write_text(p.read_text(encoding="utf-8") + "\n  - id: deneme-olgu\n    ad: {tr: Deneme, en: Test}\n"
                         "    tanim: Deneme.\n    alan: [mekanik]\n    durum: taslak\n" + yer, encoding="utf-8")
        def ozelliksiz(k):
            p = k / "olgular/olgular.yaml"
            p.write_text(p.read_text(encoding="utf-8") + "\n  - id: deneme-olgu\n    ad: {tr: Deneme, en: Test}\n"
                         "    tanim: Deneme.\n    alan: [mekanik]\n    durum: taslak\n"
                         "    yerler:\n      - {bolum: Deneme, metin_id: sozler/7/c073}\n", encoding="utf-8")
        def iki_kez(k):
            p = k / "olgular/olgular.yaml"
            p.write_text(p.read_text(encoding="utf-8") + "\n  - id: deneme-olgu\n    ad: {tr: Deneme, en: Test}\n"
                         "    tanim: Deneme.\n    alan: [mekanik]\n    durum: taslak\n" + yer
                         + yer.split("\n", 1)[1], encoding="utf-8")
        def rol_yaz(k, rol):   # iki-vazife'nin bütün olgu atıflarında (kart ve veçhe düzeyi) rolü değiştir
            p = k / "kartlar/risale/iki-vazife.yaml"
            t = p.read_text(encoding="utf-8")
            assert t.count("rol: dayanak") > 0 and "rol: ornek" not in t
            p.write_text(t.replace("rol: dayanak", f"rol: {rol}"), encoding="utf-8")
        yalniz_ornek = lambda k: rol_yaz(k, "ornek")   # noqa: E731
        yanlis_rol = lambda k: rol_yaz(k, "benzetme")  # noqa: E731
        with gecici_depo(yerli):
            r = dogrula.dogrula()
            self.assertEqual(r.hatalar, [])
            self.assertFalse(any("deneme-olgu" in u for u in r.uyarilar), r.uyarilar)
        with gecici_depo(ozelliksiz):
            self.assertTrue(any("ozellik" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(iki_kez):
            self.assertTrue(any("iki kez" in u for u in dogrula.dogrula().uyarilar))
        with gecici_depo(yalniz_ornek):
            r = dogrula.dogrula()
            self.assertEqual(r.hatalar, [])
            # K-067: olgu kartın şartı değil köprüdür; bütün olguları örnek olan kart uyarı almaz
            self.assertFalse(any("iki-vazife" in u and "örnek" in u for u in r.uyarilar), r.uyarilar)
        with gecici_depo(yanlis_rol):
            self.assertTrue(any("benzetme" in h for h in dogrula.dogrula().hatalar))

    def test_esma(self):
        # K-053: her olgu atfı bağlamdaki ismi ya da "isim bağlamda anılmıyor" notunu taşır; isim sözlükte olmalı;
        # ayette meal sözü kartın Diyanet mealinde geçmeli
        def kart(k, eski, yeni):
            p = k / "kartlar/ayet/yasin.38.yaml"
            t = p.read_text(encoding="utf-8")
            assert eski in t, eski
            p.write_text(t.replace(eski, yeni), encoding="utf-8")
        gunes = "esma: [{isimler: [sani, vahid], ifade: \"kâinât Sâni'inin vücûduna ve vahdâniyetine\", metin_id: sozler/33/pencere-21/c002}]"
        esmasiz = lambda k: kart(k, ", " + gunes, "")  # noqa: E731
        bilinmeyen = lambda k: kart(k, "isimler: [sani, vahid]", "isimler: [sani, yokisim]")  # noqa: E731
        yanlis_meal = lambda k: kart(k, gunes, "esma: [{isimler: [alim], meal: \"mealde olmayan söz\", arapca: ['36:38:7-8']}]")  # noqa: E731
        ikisi = lambda k: kart(k, gunes, gunes + ", esma_notu: isim bağlamda anılmıyor")  # noqa: E731
        with gecici_depo(esmasiz):   # K-057: Esmâ zorunlu
            self.assertTrue(any("yasin.38" in h and "esma_notu" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(bilinmeyen):
            self.assertTrue(any("yokisim" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(yanlis_meal):
            self.assertTrue(any("mealde olmayan söz" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(ikisi):
            self.assertTrue(any("yasin.38" in h and "tam olarak biri" in h for h in dogrula.dogrula().hatalar))
        rolsuz = lambda k: kart(k, ", rol: dayanak", "")  # noqa: E731
        with gecici_depo(rolsuz):   # K-057: özellik ve rol zorunlu
            self.assertTrue(any("yasin.38" in h and "'rol'" in h for h in dogrula.dogrula().hatalar))

    def test_esma_kalitimi(self):
        # K-070: Risale kartında ismi yazılmamış olgu atfı, düzeyinin hakikatinden ismi kalıtır; ayet ve hadiste
        # kalıtım yok (K-057); isim ile not birlikte yazılmaz
        v = yaml.safe_load((KOK / "kartlar/risale/hasr-bir-anda.yaml").read_text(encoding="utf-8"))
        atiflar = ortak.kart_olgu_atiflari(v)
        sinek = next(x for x, vc in atiflar if x["olgu"] == "sinekler")
        vech = next(vc for x, vc in atiflar if x["olgu"] == "sinekler")
        self.assertTrue(sinek.get("esma_kalitim"))
        self.assertEqual(sinek["esma"], vech["hakikat"]["esma"])
        self.assertNotIn("esma", next(y for y in vech["olgular"] if y["olgu"] == "sinekler"))   # dosya değişmez
        elektrik = next(x for x, _ in atiflar if x["olgu"] == "elektrik-lambalari")
        self.assertFalse(elektrik.get("esma_kalitim"))   # kendi ismi var (Hâlık), kalıtmaz
        self.assertEqual(elektrik["esma"][0]["isimler"], ["halik"])

        def kart(k, yol, eski, yeni):
            p = k / yol
            t = p.read_text(encoding="utf-8")
            assert eski in t, eski
            p.write_text(t.replace(eski, yeni, 1), encoding="utf-8")
        hadis_esmasiz = lambda k: kart(k, "kartlar/hadis/su.yaml",  # noqa: E731
            ', esma: [{isimler: [hak], ifade: "Cenâb-ı Hak", metin_id: mektubat/19/mucizat-i-ahmediye-asm/isaret-10/c042..c043}]', "")
        with gecici_depo(hadis_esmasiz):
            self.assertTrue(any("su.yaml" in h and "K-057" in h for h in dogrula.dogrula().hatalar))
        risale_ikisi = lambda k: kart(k, "kartlar/risale/hasr-bir-anda.yaml",  # noqa: E731
            "rol: dayanak}", "rol: dayanak, esma_notu: isim bağlamda anılmıyor, esma: [{isimler: [rabb], ifade: x, metin_id: sozler/10/c001}]}")
        with gecici_depo(risale_ikisi):
            self.assertTrue(any("hasr-bir-anda" in h and "birlikte yazılmaz" in h for h in dogrula.dogrula().hatalar))

    def test_metin_araligi_ve_ilgili_risale(self):
        # K-070: ayet kartının tefsir notu, cümle aralığı örtüşen Risale kartını gösterir (saklanmaz, çıkarılır)
        self.assertEqual(ortak.metin_araligi("sozler/10/parca-04/c002..c009"), ("sozler/10/parca-04", 2, 9))
        self.assertEqual(ortak.metin_araligi("sozler/10/parca-05/c001/h1/c006"), ("sozler/10/parca-05/c001/h1", 6, 6))
        self.assertIsNone(ortak.metin_araligi("gecersiz"))
        self.assertTrue(ortak.araliklar_ortusur("sozler/10/parca-04/c002..c009", "sozler/10/parca-04/c007"))
        self.assertFalse(ortak.araliklar_ortusur("sozler/10/parca-04/c013..c020", "sozler/10/parca-04/c022..c029"))
        self.assertFalse(ortak.araliklar_ortusur("sozler/10/parca-04/c010", "sozler/9/parca-04/c010"))
        kart = yaml.safe_load((KOK / "kartlar/risale/ahiretin-dunyevi-nazireleri.yaml").read_text(encoding="utf-8"))
        ids = ortak.risale_metin_idleri(kart)
        self.assertIn("sozler/10/parca-04/c046", ids)   # veçhedeki olgu atfı da sayılır
        self.assertTrue(any(ortak.araliklar_ortusur("sozler/10/parca-04/c041..c048", b) for b in ids))

    def test_maksad(self):
        # K-067: Risale kartı metnin andığı maksada bağlanır (ya da not düşer); maksat sözlükte, ifade anış sözü
        # içerir, kartta en fazla iki farklı maksat; sözlük iki kattan fazla olmaz
        satir = """  - {maksadlar: [namaz], ifade: "Ve o ta'lim ve ta'limât ise – başta namaz – ibâdettir.", metin_id: sozler/5/c038}"""
        def kart(k, yeni):
            p = k / "kartlar/risale/iki-vazife.yaml"
            t = p.read_text(encoding="utf-8")
            assert satir in t
            p.write_text(t.replace(satir, yeni), encoding="utf-8")
        bilinmeyen = lambda k: kart(k, satir.replace("[namaz]", "[yokmaksat]"))  # noqa: E731
        anissiz = lambda k: kart(k, satir.replace("[namaz]", "[tevhid]"))  # noqa: E731
        uc = lambda k: kart(k, satir.replace("[namaz]", "[namaz, hasir]")  # noqa: E731
                            + '\n  - {maksadlar: [tevhid], ifade: "tevhid", metin_id: sozler/5/c038}')
        def eksik(k):
            p = k / "kartlar/risale/iki-vazife.yaml"
            t = p.read_text(encoding="utf-8")
            p.write_text(t.replace("maksad:\n" + satir + "\n", ""), encoding="utf-8")
        def iki_kat(k):
            p = k / "maksadlar/maksadlar.yaml"
            p.write_text(p.read_text(encoding="utf-8") + """
  - id: sabah-namazi
    ad: {tr: Sabah namazı, en: Dawn prayer}
    ust: namaz
    kaynak: {ifade: "namaz", metin_id: sozler/5/c038}
    anis: [namaz]
    durum: taslak
""", encoding="utf-8")
        for degistir, beklenen in ((bilinmeyen, "sözlükte yok"), (anissiz, "anış"), (uc, "en fazla iki"),
                                   (eksik, "K-067"), (iki_kat, "iki kattan fazla")):
            with gecici_depo(degistir):
                hatalar = dogrula.dogrula().hatalar
            self.assertTrue(any(beklenen in h for h in hatalar), (beklenen, hatalar))
        with gecici_depo():
            self.assertEqual(dogrula.dogrula().hatalar, [])

    def test_risale_kopru(self):
        # K-065: Risale kartı köprü düzeninde: hakikat ve Esmâ ← temsiller → olgular; veçheler aynı üçlüyle
        r = dogrula.dogrula()
        self.assertEqual(r.hatalar, [])
        def kart(k, eski, yeni):
            p = k / "kartlar/risale/besmele-sirlari.yaml"
            t = p.read_text(encoding="utf-8")
            assert eski in t, eski
            p.write_text(t.replace(eski, yeni, 1), encoding="utf-8")
        olgusuz = lambda k: kart(k, "        olgular: [gunesin-aksi]\n", "")  # noqa: E731
        yanlis_olgu = lambda k: kart(k, "olgular: [agacin-meyveye-yonelmesi]", "olgular: [deniz]")  # noqa: E731
        bilinmeyen = lambda k: kart(k, "isimler: [malik, haakim]", "isimler: [malik, yokisim]")  # noqa: E731
        eski_alan = lambda k: kart(k, "kategori: iman_hakikati", "kategori: iman_hakikati\norijinal_ifade: eski")  # noqa: E731  # K-065: eski alan şemada yok
        ikiz = lambda k: kart(k, "  - id: devlet-namina-asker", "  - id: yolcu-ve-reis")  # noqa: E731
        # K-071: metin kopyalanmayan biçimde veçhenin özü zorunlu; çözüm metni temsil metni olmadan yazılmaz
        ozsuz = lambda k: kart(k, "      oz: Bismillah her hayrın başı", "      # oz: Bismillah her hayrın başı")  # noqa: E731
        cozumlu = lambda k: kart(k, "        cozum_id: sozler/1/c049\n", "        cozum_id: sozler/1/c049\n        cozum: Öyle de\n")  # noqa: E731
        anahtarsiz = lambda k: kart(k, "  anahtar: \"herşey ma'nen", "  # anahtar: \"herşey ma'nen")  # noqa: E731
        for bozuk, beklenen in ((olgusuz, "fiziksel temsil 'gunese-yetisemeyiz'"), (yanlis_olgu, "'deniz' bu düzeyin"),
                                (bilinmeyen, "yokisim"), (eski_alan, "orijinal_ifade"),
                                (ikiz, "temsil kimliği 'yolcu-ve-reis' tekrarlanmış"),
                                (ozsuz, "hakikatin özü ('oz')"), (cozumlu, "çözüm metni"), (anahtarsiz, "not valid under any")):
            with gecici_depo(bozuk):
                hatalar = dogrula.dogrula().hatalar
            self.assertTrue(any(beklenen in h for h in hatalar), (bozuk.__name__, hatalar))
        v = yaml.safe_load((KOK / "kartlar/risale/besmele-sirlari.yaml").read_text(encoding="utf-8"))
        self.assertTrue(ortak.risale_yeni_mi(v))
        kaynak = ortak.kart_esma_kaynaklari(v)
        self.assertIn(("temsil", "kuvvet", "yolcu-ve-reis"), {t[:3] for t in kaynak})  # Birinci Söz pilotu: temsil kuvvet veçhesinde

    def test_cevsen(self):
        # K-054: Cevşen yerinde bab cümle kimliğiyle uyuşmalı; olgunun Cevşen ifadesindeki isim sözlükte olmalı
        self.assertEqual(ortak.cevsen_babi("hizbu-envaril-hakaik/cevsen-ul-kebir/c003"), 1)
        self.assertEqual(ortak.cevsen_babi("hizbu-envaril-hakaik/cevsen-ul-kebir/c154"), 67)
        self.assertEqual(ortak.cevsen_babi("hizbu-envaril-hakaik/cevsen-ul-kebir/c229"), 100)
        self.assertIsNone(ortak.cevsen_babi("hizbu-envaril-hakaik/cevsen-ul-kebir/c230"))
        self.assertIsNone(ortak.cevsen_babi("sozler/1/c001"))

        def olgu(k, eski, yeni):
            p = k / "olgular/olgular.yaml"
            t = p.read_text(encoding="utf-8")
            assert eski in t, eski
            p.write_text(t.replace(eski, yeni, 1), encoding="utf-8")
        yanlis_bab = lambda k: olgu(k, "{isimler: [falik], bab: 20,", "{isimler: [falik], bab: 21,")  # noqa: E731
        bilinmeyen = lambda k: olgu(k, "{isimler: [falik], bab: 20,", "{isimler: [yokisim], bab: 20,")  # noqa: E731
        with gecici_depo(yanlis_bab):
            self.assertTrue(any("20. babda" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(bilinmeyen):
            self.assertTrue(any("yokisim" in h for h in dogrula.dogrula().hatalar))

    def test_fenler(self):
        # K-061: fendeki isim sözlükte olmalı; alan bilim alanlarından biri olmalı
        def esma(k, eski, yeni):
            p = k / "esmalar/esmalar.yaml"
            t = p.read_text(encoding="utf-8")
            assert eski in t, eski
            p.write_text(t.replace(eski, yeni, 1), encoding="utf-8")
        with gecici_depo(lambda k: esma(k, "{isimler: [hakem], ifade:", "{isimler: [yokisim], ifade:")):
            self.assertTrue(any("fen" in h and "yokisim" in h for h in dogrula.dogrula().hatalar))
        with gecici_depo(lambda k: esma(k, "alanlar: [kimya]", "alanlar: [simya]")):
            self.assertTrue(any("simya" in h for h in dogrula.dogrula().hatalar))

    def test_hadis_karti_ve_risale_tefsiri(self):
        # K-046: hadis kartı şemaya uyar (sunnah kimliği biçimi); K-044: incelemeden önce Risale tefsir notu
        def bozuk_hadis(k):
            yol = k / "kartlar/hadis/su.yaml"
            yol.write_text(yol.read_text(encoding="utf-8") + "sunnah: 'buhari 12'\n", encoding="utf-8")
        with gecici_depo(bozuk_hadis):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("su.yaml" in h and "sunnah" in h for h in hatalar), hatalar)
        def tefsirsiz(k):
            yol = k / "kartlar/ayet/mulk.3-4.yaml"
            t = yol.read_text(encoding="utf-8").replace("durum: taslak", "durum: incelemede")
            i = t.index("    not: >-"); j = t.index("    metin_id:", i)
            yol.write_text(t[:i] + "    not: null\n" + t[j:], encoding="utf-8")
        with gecici_depo(tefsirsiz):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("mulk.3-4" in h and "Risale tefsir notu" in h for h in hatalar), hatalar)
        def tefsirli(k):
            yol = k / "kartlar/ayet/fatiha.1.yaml"
            yol.write_text(yol.read_text(encoding="utf-8").replace("durum: taslak", "durum: incelemede"), encoding="utf-8")
        with gecici_depo(tefsirli):
            self.assertEqual(dogrula.dogrula().hatalar, [])

    def test_yer_ozeti(self):
        # K-039: veçhe yerleri kısa yazılır; sıra sayılı misal/hâdise toplanır, öteki bölümler bir kez geçer
        import ortak
        yerler = ["Birinci Misâl", "İkinci Misâl", "Üçüncü Misâl", "Beşinci Misâl",
                  "Onikinci İşâret › İkinci Misâl", "Onuncu İşâret", "Onuncu İşâret", "Beşinci Hâdise", "Birinci Hâdise"]
        self.assertEqual(ortak.yer_ozeti(yerler),
                         "Misâl 1–3, 5, Onikinci İşâret › Misâl 2, Onuncu İşâret, Hâdise 1, 5")

    def test_tekrarlanan_kavram(self):
        ek = "\n  - id: rezonans\n    ad: {tr: Rezonans}\n    durum: taslak\n"
        with gecici_depo(lambda k: _ekle(k / "kavramlar/ayet-konulari.yaml", ek)):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("zaten tanımlı" in h for h in hatalar), hatalar)

    def test_aday_kimligi_baglantiya_uymali(self):
        ek = ("\n- kaynak: yasa.larmor\n  hedef: yasa.manyetik-rezonans\n  tur: ayni_kalip\n"
              "  kuran: ekip_yorumu\n  dayanak: null\n  guven: orta\n  onaylar: []\n"
              "  aday: {kimlik: 'ortak_kavram:yasa.bloch-denklemleri~yasa.larmor', yontem: ortak_kavram}\n")
        with gecici_depo(lambda k: _ekle(k / "baglantilar/yasalar.yaml", ek)):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("bu bağlantının kartlarına ait değil" in h for h in hatalar), hatalar)

    def test_aday_karari(self):
        kayit = ("  - aday: ortak_kavram:yasa.larmor~yasa.manyetik-rezonans\n    karar: reddedildi\n"
                 "    gerekce: deneme\n    karar_veren: danisman\n    tarih: '2026-12-06'\n")

        def yaz(k: Path, n: int):
            (k / "adaylar/kararlar.yaml").write_text("kararlar:\n" + kayit * n, encoding="utf-8")

        with gecici_depo(lambda k: yaz(k, 1)):
            r = dogrula.dogrula()
        self.assertEqual(r.hatalar, [])
        self.assertEqual(len(r.aday_kararlari), 1)
        with gecici_depo(lambda k: yaz(k, 2)):
            hatalar = dogrula.dogrula().hatalar
        self.assertTrue(any("zaten bir karar var" in h for h in hatalar), hatalar)


class VeritabaniTesti(unittest.TestCase):
    """vt_derle.py'yi ayrı süreçte, sentetik bir Tanzil dosyasıyla çalıştırır."""

    def _derle(self, veri: Path, cikti: Path, *ek: str) -> subprocess.CompletedProcess:
        ortam = {**os.environ, "NIZAM_VERI": str(veri), "PYTHONUTF8": "1",
                 "NIZAM_KORPUS_KAYDI": str(ozetsiz_kayit(veri.parent))}
        ortam.pop("GITHUB_ACTIONS", None)
        return subprocess.run([sys.executable, str(KOK / "araclar/vt_derle.py"), "--cikti", str(cikti), *ek],
                              cwd=KOK, env=ortam, capture_output=True, text=True)

    def test_tanzil_yoksa_tam_derleme_durur(self):
        with tempfile.TemporaryDirectory() as d:
            sonuc = self._derle(Path(d) / "veri", Path(d) / "c" / "nizam.db", "--tam")
            self.assertEqual(sonuc.returncode, 1, sonuc.stdout + sonuc.stderr)
            self.assertFalse((Path(d) / "c" / "nizam.db").exists())

    def test_derleme(self):
        with tempfile.TemporaryDirectory() as d:
            veri = Path(d) / "veri"
            (veri / "korpus/tanzil-uthmani").mkdir(parents=True)
            (veri / "korpus/tanzil-tr-diyanet").mkdir(parents=True)
            sentetik_tanzil(veri / "korpus/tanzil-uthmani/quran-uthmani.txt")
            sentetik_tanzil(veri / "korpus/tanzil-tr-diyanet/tr.diyanet.txt")
            cikti = Path(d) / "c" / "nizam.db"
            sonuc = self._derle(veri, cikti, "--tam")
            self.assertEqual(sonuc.returncode, 0, sonuc.stdout + sonuc.stderr)
            site = subprocess.run([sys.executable, str(KOK / "araclar/site_uret.py"), "--vt", str(cikti)],
                                  cwd=KOK, capture_output=True, text=True)
            self.assertEqual(site.returncode, 0, site.stdout + site.stderr)
            for ad in ("index.html", "manevi.html", "harita.html", "adaylar.html", "durum.html", "veritabani.html",
                       "site.css", "adaylar.csv"):
                self.assertTrue((cikti.parent / ad).exists(), ad)
            # Durum (K-037): kart sayısı ve bütün bağlantılar (hakem onayı bekleyenler) görünür
            durum = (cikti.parent / "durum.html").read_text(encoding="utf-8")
            r = dogrula.dogrula()
            self.assertIn(f"<b>{len(r.kartlar)}</b><span>kart</span>", durum)
            bekleyen = len(r.baglanti_onay) - sum(1 for v in r.baglanti_onay.values() if v)
            self.assertEqual(durum.count(" → <a href="), bekleyen)
            kartlar = dogrula.dogrula().kartlar
            yasalar = [k for k in kartlar if k.tur == "yasa"]
            katalog = (cikti.parent / "manevi.html").read_text(encoding="utf-8")
            # Manevi: ayet, hadis, Risale; yasalar Maddi sayfalarında (K-030, K-031)
            self.assertEqual(katalog.count('class="kart t-'), len(kartlar) - len(yasalar))
            self.assertNotIn('class="kart t-yasa', katalog)
            self.assertIn('class="v v1"', katalog)
            # Slaytlar siteden kalktı (K-030): hiçbir sayfa slaytlar.html'e bağlanmaz
            for sayfa in cikti.parent.glob("*.html"):
                self.assertNotIn("slaytlar.html", sayfa.read_text(encoding="utf-8"), sayfa.name)
            # Bilim: dizin + her yasa için bir sayfa; solda ağaç, görsel varsa betikleri
            bilim = cikti.parent / "maddi"
            self.assertTrue((bilim / "index.html").exists())
            self.assertTrue((cikti.parent / "canli" / "ortak.js").exists())
            for k in yasalar:
                sayfa = (bilim / (k.yol.stem + ".html")).read_text(encoding="utf-8")
                self.assertIn('class="agac"', sayfa)
                self.assertIn('class="aktif"', sayfa)
                if (KOK / "gorseller/canli" / (k.yol.stem + ".js")).exists():
                    self.assertIn(f'src="../canli/{k.yol.stem}.js"', sayfa)
                    self.assertTrue((cikti.parent / "canli" / (k.yol.stem + ".js")).exists())
            db = sqlite3.connect(cikti)
            q = lambda s: db.execute(s).fetchall()  # noqa: E731
            self.assertEqual(q("SELECT COUNT(*) FROM ayet WHERE korpus = 'tanzil-uthmani'"), [(6236,)])
            self.assertEqual(q("SELECT COUNT(*) FROM ayet WHERE besmele_ofset > 0"), [(112,)])
            kart_sayisi = len(dogrula.dogrula().kartlar)
            self.assertEqual(q("SELECT COUNT(*) FROM dugum WHERE tur NOT IN ('kavram', 'olgu', 'esma', 'maksad')"), [(kart_sayisi,)])
            # K-053: her isim bir düğüm; bağlamda yazılan her isim esma_atif'e bir satır
            esma_sayisi = sum(len(v["esmalar"]) for _, v in ortak.esma_dosyalarini_yukle()[0])
            self.assertEqual(q("SELECT COUNT(*) FROM dugum WHERE tur = 'esma'"), [(esma_sayisi,)])
            self.assertGreater(q("SELECT COUNT(*) FROM esma_atif")[0][0], 0)
            self.assertEqual(q("SELECT COUNT(*) FROM esma_atif WHERE esma NOT IN (SELECT id FROM dugum)"), [(0,)])
            # K-054: Cevşen yeri yazılı her isim bir satır (olgu boş); olgu satırları sözlükteki olgulara gider
            cevsenli = sum(1 for _, v in ortak.esma_dosyalarini_yukle()[0] for x in v["esmalar"] if x.get("cevsen"))
            self.assertEqual(q("SELECT COUNT(*) FROM esma_cevsen WHERE olgu IS NULL"), [(cevsenli,)])
            self.assertEqual(q("SELECT COUNT(*) FROM esma_cevsen WHERE olgu IS NOT NULL AND olgu NOT IN (SELECT id FROM dugum)"), [(0,)])
            # K-061: fen yerleri isimlere, fenler bilim alanlarına
            self.assertGreater(q("SELECT COUNT(*) FROM esma_fen")[0][0], 0)
            self.assertEqual(q("SELECT COUNT(*) FROM esma_fen WHERE esma NOT IN (SELECT id FROM dugum)"), [(0,)])
            self.assertGreater(q("SELECT COUNT(*) FROM fen_alan")[0][0], 0)
            # Olgular (K-049): sözlükteki her olgu bir düğüm; atıflar dugum_olgu'da
            r = dogrula.dogrula()
            self.assertEqual(q("SELECT COUNT(*) FROM dugum WHERE tur = 'olgu'"), [(len(r.olgular),)])
            atif = sum(len(ortak.kart_olgu_atiflari(k.veri)) for k in r.kartlar)
            self.assertEqual(q("SELECT COUNT(*) FROM dugum_olgu"), [(atif,)])
            # Kartsız Risale yerleri (K-051): olgu_yer'de, her biri bir olgu düğümüne bağlı
            yer = sum(len(o.get("yerler") or []) for o in r.olgular.values())
            self.assertTrue(yer)
            self.assertEqual(q("SELECT COUNT(*) FROM olgu_yer"), [(yer,)])
            self.assertEqual(q("SELECT COUNT(*) FROM kenar"), [(len(dogrula.dogrula().baglantilar),)])
            self.assertEqual(q("SELECT ad FROM korpus ORDER BY ad"), [
                ("quran-ai-diyanet",), ("quran-ai-onbellek",), ("sunnah-com-secki",), ("tanzil-tr-diyanet",),
                ("tanzil-uthmani",)])
            # Sentetik Tanzil gerçek metinle eşleşmez: çapraz denetim farkları kaydeder ama derlemeyi durdurmaz
            self.assertEqual(q("SELECT COUNT(*) FROM capraz_denetim WHERE esit = 0 AND tur = 'kuran_metni'")[0][0],
                             q("SELECT COUNT(*) FROM ayet WHERE korpus = 'quran-ai-onbellek'")[0][0])
            self.assertTrue(q("SELECT * FROM yontem_basarisi"))
            self.assertEqual(q("PRAGMA foreign_key_check"), [])
            db.close()


if __name__ == "__main__":
    unittest.main()
