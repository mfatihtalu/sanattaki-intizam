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


def _ekle(yol: Path, metin: str) -> None:
    yol.write_text(yol.read_text(encoding="utf-8") + metin, encoding="utf-8")


class DogrulaTesti(unittest.TestCase):
    def test_depo_temiz(self):
        self.assertEqual(dogrula.dogrula().hatalar, [])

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
            for ad in ("index.html", "katalog.html", "harita.html", "adaylar.html", "veritabani.html", "site.css", "adaylar.csv"):
                self.assertTrue((cikti.parent / ad).exists(), ad)
            katalog = (cikti.parent / "katalog.html").read_text(encoding="utf-8")
            self.assertEqual(katalog.count('class="kart t-'), len(dogrula.dogrula().kartlar))
            self.assertIn('class="v v1"', katalog)
            db = sqlite3.connect(cikti)
            q = lambda s: db.execute(s).fetchall()  # noqa: E731
            self.assertEqual(q("SELECT COUNT(*) FROM ayet WHERE korpus = 'tanzil-uthmani'"), [(6236,)])
            self.assertEqual(q("SELECT COUNT(*) FROM ayet WHERE besmele_ofset > 0"), [(112,)])
            kart_sayisi = len(dogrula.dogrula().kartlar)
            self.assertEqual(q("SELECT COUNT(*) FROM dugum WHERE tur != 'kavram'"), [(kart_sayisi,)])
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
