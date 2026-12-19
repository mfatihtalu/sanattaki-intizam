# CLAUDE.md — Sanattaki İntizam

Bu dosya, bu depoda çalışan Claude oturumları için proje özetidir. Kullanıcıyla **Türkçe** konuş.

## Proje

Bir öğretim üyesi (danışman, Bilgisayar Mühendisliği, İnönü Üniversitesi) ve doktora öğrencisinin ortak çalışması. Amaç, dört alanı derleyip anlamlı bir yapıya kavuşturmak ve en özlü görsel slaytlarla anlatmak:

1. **Bilimsel yasalar, kuramlar, teoremler** (temel bilimler ve mühendislik)
2. **Kur'anî hakikatler**: Risale-i Nur'un açıkladığı ayetler (K-069; önceki kalıp taramasından, yemin ve "bakmaz mısınız" ayetlerinden, Risale'nin açıkladıkları kaldı)
3. **Hadisler**: Risale-i Nur'un andığı ve açıkladığı hadisler (Mu'cizât-ı Ahmediye'nin rivayetleri dâhil, K-047)
4. **Risale-i Nur'da işaret edilen kanunlar** (ör. nuraniyet, şeffafiyet sırları)

Bu katalog ileride bir doktora tezine zemin hazırlayacak. En olası tez yönü: bilimsel ve klasik metinlerden, dil modeli destekli ve uzman doğrulamalı, türü belli bağlantılara dayalı bir bilgi çizgesi inşası.

Danışman beyin MRI segmentasyonu ve registrasyonu üzerinde çalıştı; MR verisinin elde edilme süreci daha önce bir derste incelendi. MR fiziğinin temel kavramlarını uzun uzun açıklamaya gerek yok.

## Çerçeve (danışmanın kararı, K-008)

Kâinat ve Kur'an aynı Zât'ın eserleridir: kâinat kudretinin, Kur'an kelâmının eseri. Biri diğerini tefsir eder; ikisi uyum içindedir. Bilimsel yasalar "şeriat-ı fıtriye"nin (tekvinî şeriat) maddeleridir.

| Alan | Çerçevedeki yeri | Doğrulama ölçütü |
|---|---|---|
| Bilimsel yasa | Şeriat-ı fıtriyenin bilimce keşfedilmiş maddeleri | Deney, matematik, orijinal kaynak |
| Ayet | Kelâm; kâinata bakmaya davet eder | Tefsir: yalnız Risale-i Nur (K-044) |
| Hadis | Risale'nin andığı ve açıkladığı hadis; tema kartında birçok rivayet | Risale'deki yer (cümle kimliği); metin ve numara yalnız sunnah.com, sıhhat hükmü verilmez (K-024, K-046) |
| Risale kanunu | Köprü: fiziksel temsille hakikati anlatır | Metinsel tespit: eser, bölüm, e-Risale cümle kimliği (K-043) |

Her alan kendi ölçütüyle derlenir; alanlar arası ilişkiler **türü belli bağlantılarla** kurulur.

**Çalışma sırası (K-040):** önce Maddi ve Manevi kartların inşası tamamlanır (Faz 1, şimdi); düğümler arası bağlantılar ondan sonra kurulur (Faz 2). `baglantilar/` dosyaları şimdilik boştur.

**İki kanat (K-045):** Manevi kanat Risale-i Nur merkezlidir: Külliyat Sözler'in Birinci Söz'ünden başlayarak sırayla taranır; hakikatler, sırlar, düsturlar ve kanunlar özlü kartlarda toplanır, Risale'nin açıkladığı ayet ve hadisler de kart olur. Bilim kanadını öğrenci her gün genişletir; o da yasaları özlü kartlarda toplar. Amaç iki düğüm bulutunu Faz 2'de birleştirmek: maddi keşiflerle manevi hakikatlerin ışığını birlikte kullanmak. Kart birimi hakikattir; kart sayısını çoğaltmak amaç değildir.

**Ayet ve hadis kartı Risale merkezli (K-069; K-048'in yerine).** Ayet ya da hadis kartı yalnız Risale-i Nur'un kendisinin açıkladığı (tefsir ettiği, anlattığı) ayet ya da hadis için açılır; Risale'nin geçerken andığı ayet ve hadis yalnız ilgili Risale kartının `kuran_atiflari` alanında kalır. Olgu kartın şartı değil, köprüsüdür (K-067 ile aynı). Kalıp taraması (tefekkür, akıl, nazar, kasem vb.) bırakıldı.

**Olgu: köprü düğümü (K-049).** Kur'an, hadis ve Risale-i Nur'da yer alan maddi olgular, dayandıkları manevi hakikatlerle bilimsel yasalar arasında köprüdür: **manevi hakikat ← olgu → bilimsel yasa**. Olgu `olgular/olgular.yaml` sözlüğünde bir kez tanımlanır; ayet, hadis ve Risale kartları `olgular` alanıyla ona atıf yapar; Faz 2'de olgudan yasaya bağ kurulur.

**Risale kartı köprünün kendisidir (K-065).** Hakikat ve Esmâ (sol, manevi) ← Temsil (orta: hakikati akla yaklaştıran) → Olgu (sağ, maddi; Faz 2'de yasaya). Risale temsil yöntemiyle akla uzak hakikatleri zihne yaklaştırır; temsil kartın merkezindedir. Beşerî temsil (reis, asker, pâdişah) hakikate eşlenir; fiziksel temsil (güneş ve ayna) aynı zamanda olgudur. Temsil ile hakikat arasındaki unsur eşlemesi yalnız metnin kendisi kuruyorsa yazılır.

**Manevi çekirdekler: dört maksat (K-067).** Risale kartının ölçütü özlü hakikat ve temsildir: her Söz'ün (taranan her bölümün) özlü hakikati ve onu akla yaklaştıran temsili kart olur; olgu kartın şartı değil, bilime köprüsüdür. Manevi çizgenin çekirdekleri Risale'nin kendi sayışıyla Kur'an'ın dört asıl maksadıdır: Tevhid, Nübüvvet, Haşir, Adâlet ile İbâdet (`maksadlar/maksadlar.yaml`, kapalı sözlük, en fazla iki kat; ikinci kat yalnız danışman kararıyla: namaz, adâlet ile ibâdet altında, K-068). Her Risale kartı metnin bağlamda (cümle → paragraf → bölüm) andığı maksada `maksad` alanıyla bağlanır (birebir ifade, cümle kimliği; ifade maksadın anış sözünü içerir; kartta en fazla iki maksat) ya da `maksad_notu: maksat bağlamda anılmıyor`. Kartın kendi kavramları düğüm olmaz. Yapı: Esmâ ve maksatlar (üst) ← hakikat kartları (orta) → olgular → yasalar (Faz 2).

**Temsilin çözümü olguya varıyorsa kart (K-066).** Beşerî temsilin çözümünde metin bir temsil unsurunu maddi bir olguya eşliyorsa ("Bütün vefiyât ... terhisâttır") ya da hakikati bir olgunun işleyişinden çıkarıyorsa ("Mâdem herşey elimizden çıkacak"), o olgu dayanaktır ve kart açılır; çözüm yalnız manevi unsurlara varıyorsa da kart açılır, ama olgusu olmadığı için henüz bilime köprü değildir (K-067).

**Kart az, olgu zengin (K-051).** Yasaya bağı olgunun adı değil, metnin olguda vurguladığı **özellik** taşır: her olgu atfına `ozellik` ve `rol` (`dayanak`: hakikat olgunun işleyişine dayanıyor; `ornek`: olgu benzetme ya da örnek olarak geçiyor) yazılır. Risale kartı yalnız dayanak olgusu olan hakikate açılır; olgunun yalnız örnek olarak geçtiği yer kart açılmadan olgu sözlüğünde olgunun `yerler` listesine (bölüm, cümle kimliği, özellik) yazılır.

**Esmâ: temel katman (K-053).** Her olgu bir isme dayanır: **Esmâ → olgu**. Her olgu atfına ve kartsız yere, metnin **o bağlamda kendisinin andığı** isim yazılır (`esma`: isimler, birebir ifade, cümle kimliği; ayette meal sözü ve Arapça kelimeler); metin bir isim anmıyorsa tahmin edilmez: `esma_notu: isim bağlamda anılmıyor`. **Risale kartında kalıtım (K-070):** atıf kendi ismini ya da notunu yazmazsa düzeyinin (kart ya da veçhe) hakikatinin isimlerini kalıtır; elle yalnız atfın bağlamında farklı bir isim anılan yer yazılır. Özellik de bağlamdan okunur ve dayandığı ismi yansıtır. İsimler `esmalar/esmalar.yaml` sözlüğündedir; Risale'nin adını andığı fenler ve dayandığı ya da tanıttırdığı isimler aynı dosyanın `fenler` bölümünde, karşılık geldikleri bilim alanlarıyla (K-061: biyoloji → tıb, nebâtât ve hayvanat; yer ve uzay → kozmoğrafya; mekanik ve mühendislik → makine; kimya → kimya; optik, termodinamik, bilgi ve sinyal için Risale'de adı anılan fen yok). **İsimler Cevşenü'l-Kebîr'den öğrenilir (K-054):** her ismin Cevşen'deki yeri sözlükte `cevsen`; Cevşen bir olguyu ya da olguda görünen işi anıyorsa o ifade ve çağırdığı isim olgu sözlüğünde olgunun `cevsen` listesinde (K-055).

## Depo yapısı

```
sema/                 # JSON şemaları (ortak, yasa, ayet, hadis, risale, baglanti, kavram, olgu, esma) + baglanti_turleri.yaml
kartlar/<tur>/        # her kart ayrı YAML; tur ∈ {yasa, ayet, hadis, risale}
baglantilar/          # bağlantı listeleri (ilişkiler kartlarda DEĞİL, burada): yasalar.yaml (yasa-yasa), pilot-mr.yaml ve kopruler.yaml (alanlar arası); Faz 2'ye kadar boş (K-040)
kavramlar/            # kavram sözlüğü (kaliplar.yaml, ayet-konulari.yaml); K-023
olgular/              # olgu sözlüğü (olgular.yaml): hakikat ile yasa arasında köprü düğümleri; K-049
esmalar/              # isim sözlüğü (esmalar.yaml): temel katman, olguların dayandığı isimler ve Risale'nin isme dayandırdığı fenler; K-053
maksadlar/            # maksad sözlüğü (maksadlar.yaml): manevi çekirdekler, Kur'an'ın dört asıl maksadı; K-067
adaylar/kararlar.yaml # keşif adaylarından reddedilen/ertelenenler; K-023
kaynaklar/            # kaynakca.bib, korpuslar.yaml (dış korpus kaydı, K-022); önbellekler: kuran-metni.yaml (Arapça, quran.ai),
                      #   meal-diyanet.yaml (Diyanet meali, quran.ai; K-025), hadis-metni.yaml (sunnah.com; K-024)
sablonlar/            # yeni kart şablonları (yeni-*.yaml) ve slayt stili (stil.css)
araclar/              # ortak, dogrula, slayt_uret, ayet_cikar; korpus, korpus_indir, hadis_al, cizge, kesif, vt_derle (+ vt_sema.sql), site_uret
gorseller/canli/      # bilim sayfalarının canlı görselleri: <yasa-dosya-adı>.js + ortak.js (K-030)
testler/              # unittest; her istekte GitHub'da çalışır
notlar/               # karar-gunlugu.md, risale-taramasi.md (tarama kaydı, K-045), ayet-derlemesi.md, mimari.md (veri mimarisi), sistem-incelemesi.md (K-037)
ciktilar/             # üretilen dosyalar (git'e girmez): site (index, manevi, olgular, maddi/, canli/, harita, adaylar, durum, veritabani), nizam.db; yerelde slaytlar
veri/                 # ham veri (git'e girmez): veri/korpus/<ad>/ (korpus_indir.py), PDF'ler
```

## Komutlar

```bash
conda activate nizam
python araclar/dogrula.py              # her değişiklikten sonra çalıştır; hata varsa çıkış kodu 1
python araclar/dogrula.py --uyarilar-hata
python araclar/slayt_uret.py           # ciktilar/slaytlar.qmd
python araclar/slayt_uret.py --mana    # tefekkür katmanı açık
python araclar/slayt_uret.py --turler yasa,risale --en-az-durum incelemede
quarto render ciktilar/slaytlar.qmd    # HTML (asıl tasarım) + PowerPoint (düz, düzenlenebilir taslak)
quarto render ciktilar/slaytlar.qmd --to revealjs   # yalnız HTML (hızlı)
python araclar/ayet_cikar.py 2:44             # ayeti kapsayan kartı siler (bakara.44 de olur) ve qmd'yi üretir; render elle
python araclar/korpus_indir.py                # dış korpusları indir/doğrula (--kontrol, --guncelle, --yalniz <ad>)
python araclar/vt_derle.py                    # ciktilar/nizam.db (--tam: Tanzil zorunlu)
python araclar/site_uret.py                   # site: ciktilar/index.html, manevi, olgular, maddi/, harita, adaylar (+csv), durum, veritabani
python araclar/hadis_al.py                    # kartların andığı hadisler → kaynaklar/hadis-metni.yaml (SUNNAH_API_KEY; --liste anahtarsız)
python -m unittest discover -s testler        # araç testleri
```

**Bir değişikliği bitmiş sayma koşulu:** `python araclar/dogrula.py` "✓ Hata yok." demeli; `araclar/`, `sema/`, `kavramlar/`, `olgular/`, `esmalar/` veya `maksadlar/` değiştiyse `python -m unittest discover -s testler` de geçmeli; `gorseller/canli/` değiştiyse `node --check` (GitHub da sınar) ve sayfayı tarayıcıda dar ve geniş ekranda açıp bakmak.

## Veri mimarisi (K-021, K-022, K-023; ayrıntı `notlar/mimari.md`)

- Doğruluğun kaynağı git'teki YAML dosyalarıdır. `ciktilar/nizam.db` bunlardan ve korpuslardan **derlenir**; veritabanında elle değişiklik yapma, kalıcı her bilgi bir YAML dosyasına yazılır.
- Dış korpuslar `kaynaklar/korpuslar.yaml` kaydındadır (adres, lisans, sha256); dosyaları `veri/korpus/` altındadır ve depoya girmez. Yeni korpus eklemek karar günlüğü kaydı ister; lisansı yayımlamaya izin vermiyorsa `yayin: hayir`. Bulut oturumunda tanzil.net'e erişim yoksa Tanzil'i GitHub indirir; yerelde `vt_derle.py` Tanzil olmadan da çalışır (`--tam` olmadan).
- Slaytlardaki Arapça metin hâlâ quran.ai önbelleğidir (K-017); veritabanı onu Tanzil'le harf iskeletinde karşılaştırır. Fark çıkarsa (`capraz_denetim`, GitHub uyarısı) o ayeti `fetch_quran` ile yeniden al ve karşılaştır; önbelleği Tanzil'e göre düzeltme.
- **Kavramlar:** kartın `kavramlar` alanı sözlükteki kimlikleri alır (`kavramlar/*.yaml`). Yeni kavram için önce sözlüğe ekle (tek cümle tanım, `durum: taslak`). Bir kavramı iki alandan kartlara bağlamak ekip yorumudur; birleştirme isteğinde gerekçesini yaz.
- **Olgular (K-049):** kartın `olgular` alanı olgu sözlüğündeki kimliklere atıf yapar: `{olgu: gunes, arapca: ['91:1:1-2']}` (ayet), `{olgu: koklerin-tasi-delmesi, metin_id: ...}` (Risale, hadis); hadis tema kartında ve derleme ayet kartında veçheye de yazılır. Yeni olgu için önce sözlüğe ekle: iki dilli ad, tek cümlelik tarafsız tanım (olgunun kendisi; bilimsel açıklaması yasa kartındadır), bilim kanadının `alan`ları (yasa etiketleriyle aynı), `durum: taslak`. Var olan olguyu kullan, aynısını yeniden açma. Hadislerdeki hârika hâdiselerde olgu, hâdisenin aştığı olağan işleyiştir. Atıfta `ozellik` (metnin olguda vurguladığı özellik, kısa, ekip sözüyle) ve `rol` (`dayanak` | `ornek`) yazılır (K-051; zorunlu, K-057); kart açılmayan Risale yeri sözlükte olgunun `yerler`ine: `{bolum: "Sözler › Yedinci Söz", metin_id: sozler/7/c073, ozellik: "..."}`. Ne bir kartta ne bir yerde anılan olgu doğrulayıcıda uyarıdır; bütün olguları örnek olan Risale kartı da uyarıdır. Veritabanında `olgu.<kimlik>` düğümü, `dugum_olgu` tablosu (özellik ve rol sütunlarıyla) ve `olgu_yer` tablosu.
- **Esmâ (K-053):** atıfta `esma: [{isimler: [kadir, celil], ifade: "Kadîr‑i Zülcelâl", metin_id: ...}]` (ifade eklentiden birebir, `cite` ile doğrulanır). **Risale merkezde (K-064):** ayet ve hadiste de isim ve özellik Risale'nin o ayeti ya da hadisi anlattığı yerden okunur (`find_ayah` → bağlamında okuma → `cite`; o yer tefsir notu da olur); meal sözünden isim okunmaz (şema `meal`/`arapca` biçimini hâlâ tanır ama kullanılmaz). Risale ayete değinmiyorsa not bunu söyler ve `esma_notu` kalır. Bağlam: önce cümle, sonra paragraf, sonra bölüm. Türevle anılan isim kökle yazılır (Rahmâniye → rahman, Ehadiyet → ehad, Rubûbiyet → rabb, İlâhî/Ulûhiyet → allah, Zülcelâl → celil, Zülcemâl → cemil). İsim anılmıyorsa `esma_notu: isim bağlamda anılmıyor`; ikisi birlikte yazılmaz (şema); ayet, hadis ve kartsız yerde biri zorunludur (K-057), Risale kartının olgu atfında ikisi de yazılmazsa isim hakikatten kalıtılır (`ortak.esma_kalit`, K-070; doğrulayıcı, veritabanı ve site kalıtılmış ismi kullanır). Yeni isim önce sözlüğe (`esmalar/esmalar.yaml`, `durum: taslak`) ve Cevşen'deki yeriyle: `cevsen: {bab, metin_id: hizbu-envaril-hakaik/cevsen-ul-kebir/c…, ifade}` (eklentide `read_section hizbu-envaril-hakaik/cevsen-ul-kebir`; ifade birebir, `cite` ile doğrula; kaynak risaleoku.com). **Cevşen (K-054, K-055):** Cevşen olguyu **ya da olguda görünen işi (fiili)** anıyorsa olgu sözlüğüne `cevsen: [{isimler, bab, metin_id, ifade}]` (ör. kuru toprağın suyla canlanması: ihyâ → Muhyî, Hayy); kelimeye değil işe bak; isim ifadede manayı taşıyan kelimeden okunur ve ifade o ismin manasını çağrıştırmalı: manayı taşıyan fiil ism-i fâile döner (yukallibu → Mukallib), "ceale" (kılmak) gibi genel fiilden isim türetilmez ("Güneş'i kandil kılan" → Münevvir; K-058); Cevşen ne olguyu ne işini anıyorsa yazılmaz. Bab numarasını doğrulayıcı cümle kimliğinden denetler. Doğrulayıcı: ayet ve hadiste isim ya da notun yokluğu ve her yerde ikisinin birden yazılması hata (K-057, K-070); sözlükte olmayan isim ve mealde geçmeyen söz hata. Fen (K-061): yalnız Risale'nin adını andığı fen eklenir; `fenler: [{id, ad, alanlar, yerler: [{isimler, ifade, metin_id}], durum}]`; fen-alan eşlemesi ekip okumasıdır. Veritabanında `esma.<kimlik>` düğümü, `esma_atif`, `esma_fen`, `fen_alan`, `esma_cevsen`; sitede Esmâ sayfası ve Maddi sayfasındaki alan-fen listesi.
- **Keşif adayları** (`ciktilar/adaylar.html`, veritabanında `aday`) iddia değil öneridir. Kullanıcı bir adayı kabul ederse bağlantıyı normal kurallarla ekle (tür, yön, `kuran`, dayanak, güven) ve `aday: {kimlik, yontem, skor}` yaz; reddeder veya ertelerse `adaylar/kararlar.yaml`'a gerekçesiyle kaydet. Adaydan doğan bağlantı `ekip_yorumu`dur; metnin kendisi kuruyorsa okunup doğrulandıktan sonra `kaynak_metin`.
- Yeni keşif yöntemi: `araclar/kesif.py` içindeki `YONTEMLER`'e ekle, test yaz, `notlar/mimari.md` tablosunu güncelle. Yöntem yalnız bağlanabilir çiftleri önerir; dışlanan türleri asla önermez. Kanıtı ancak ekip yorumuna dayanak olabilen yöntemler (ortak kavram, metin benzerliği) yalnız metinle ya da tefsirle kurulabilen türleri (`anlatir`, `tefsir_eder`, `temsil_olarak_kullanir`) önermez (`_cift(..., yalniz_ekip_yorumu=True)`, K-037).

## Ekip ve iş bölümü

- **Öğrenci** (GitHub: `melikemervetemel`): bilimsel yasalar: `kartlar/yasa/`, yasa-yasa bağlantıları `baglantilar/yasalar.yaml`.
- **Danışman** (GitHub: `mfatihtalu`): ağırlıkla Kur'an, hadis ve Risale: `kartlar/ayet/`, `hadis/`, `risale/`, alanlar arası bağlantılar `baglantilar/pilot-mr.yaml`. Zaman zaman bilimsel kısımda da çalışır: yasa kartı yazar, yasa-yasa bağlantısı ekler veya öğrencinin kartlarını gözden geçirir (K-011).
- **Hakemler (K-041):** bilim alanında öğrenci; ilahiyat, Risale ve bilim alanlarında danışman. Kartların ve (Faz 2'de) bağlantıların hakem onayı bunlardan gelir.
- Kartın `sorumlu` alanı işi kimin yürüttüğünü gösterir: `doktora-ogrencisi` veya `danisman`. Yeni kartta kullanıcıya göre doldur (git kullanıcısı `mfatihtalu` ise `danisman`); yasa kartı olsa bile danışmanın yazdığı kart `danisman` olur.
- Danışman yasa alanında çalışırken öğrencinin üzerinde çalıştığı bir kartı doğrudan değiştirmek yerine önerisini birleştirme isteğinde yorum olarak bırakır; yeni bir yasa kartına başlamadan öğrencinin aynı yasaya başlamadığı kontrol edilir.
- Ortak depo: `github.com/mfatihtalu/sanattaki-intizam` (**herkese açık**, K-020). İçine giren her şey geçmişiyle birlikte görünür: telifli metin (tefsir veya kitap PDF'i, uzun alıntı), parola, kişisel veri depoya konmaz; Risale ve tefsir alıntıları kısa ve kaynaklı kalır. Herkes kendi bilgisayarında çalışır; sunucu yalnız ağır işler içindir.
- Ortak dosyalar (`kaynaklar/kaynakca.bib`, `notlar/karar-gunlugu.md`, `sema/`, `araclar/`) çakışmaya açıktır: kaynakçaya girdi, ilgili alanın bölümüne eklenir; şema ve araç değişikliği ayrı `sema/` veya `arac/` dalında, konuşularak yapılır.

## Web sitesi ve slaytlar

- Web: https://mfatihtalu.github.io/sanattaki-intizam/ (`main`'e her birleştirmede GitHub derleyip yayınlar, K-020, K-028, K-030, K-031; `.github/workflows/site.yml`). Üst menü: Ana sayfa, Esmâ, Maksatlar, Manevi, Maddi, İlişki haritası, Durum, Veritabanı. Ana sayfada en üstte **Esmâ · temel** (K-053) ve yanında **Maksatlar · çekirdek** (K-067), altında köprü düzeni: **Manevi** (Ayetler, Hadisler, RisoNur) ⟷ **Köprü** (Olgular) ⟷ **Maddi** (Bilimsel). "Çizge ve keşif" kutuları (Kavramlar, Bağlantılar, Keşif adayı) Faz 1 boyunca ana sayfada yok (K-052); sayfaları duruyor. Ana sayfa (`index.html`) → **Esmâ** `esma.html` (her isim, Risale'nin ona dayandırdığı fen ve ona dayanan olgular; K-053), **Maksatlar** `maksad.html` (her maksat, ona dayanan Risale kartları, onlardan olgulara ve isimlere giden yollar; K-067), **Manevi** `manevi.html` (ayet, hadis, Risale kartları; Risale kartları eser başlıkları altında Külliyat sırasıyla, `ortak.risale_kart_sirasi`, slaytlarda da; K-063), **Olgular** `olgular.html` (köprü: her olgu ve onu anan kartlar, Faz 2'de yasası; K-049), **Maddi** `maddi/` (her yasa için bir sayfa), `harita.html` (ilişki haritası), `adaylar.html` (keşif adayları), `durum.html` (ilerleme ve açık işler: tekrar eden doğrulama notları, hakem bekleyen bağlantılar, eksikler; K-037), `veritabani.html` (+ `nizam.db`). Kart ve bağlantı sayıları için tek kaynak Durum sayfasıdır; aşağıdaki "Mevcut durum" yalnız özet. Site sayfalarını `araclar/site_uret.py` veritabanından üretir; yeni bir görünüm gerekiyorsa oraya eklenir. Kullanıcıya bağlantı verirken bu adresleri kullan; yapılan iş ancak `main`'e birleşince orada görünür.
- **Maddi (K-030, K-031, K-036):** `maddi/index.html` ve her yasa kartı için `maddi/<dosya-adı>.html` (ör. `maddi/larmor.html`). Bölüm adları Manevi ve Maddi; kart türlerinin adları (Kur'an, Hadisler, Risale-i Nur, Bilim) değişmez. Solda alanlara göre ağaç (aramalı); sayfada önce canlı görsel, sonra denklem, nasıl çalışır (`calisma_prensibi`), kullanım, sınırlar, keşif, bağlantılar; tefekkür notu ayrı "mana katmanı" kutusunda. Canlı görsel `gorseller/canli/<dosya-adı>.js` dosyasıdır (düz JavaScript, kütüphanesiz; ortak araçlar `gorseller/canli/ortak.js`, `window.Canli`); dosya yoksa sayfa "henüz hazırlanmadı" der ve `dogrula.py` uyarır (K-037). Yeni yasa kartı açılınca görseli de yazılır: kartın kendi değerlerini kullanır, abartılan veya şematik olan her şeyi görselin altındaki notta söyler, `prefers-reduced-motion`'da durur. Görseller sade olur (K-036): yasayı tek bir hareketli sahnede gösterir, üstünde tek cümlelik başlık, en fazla bir kaydırıcı (gerekirse bir kutucuk ya da düğme) ve tek satırlık okuma.
- Slaytlar siteye konmaz (K-030). `slayt_uret.py` yerel kullanım için kalır; doğrulama iş akışı yalnız kaynağını üretip sınar. Kullanıcı yerelde derlediği `ciktilar/slaytlar.html` dosyasını doğrudan açabilir. Birleştirme isteğinin önizlemesi: isteğin Checks → Site → Artifacts. Oturuma bağlı bir `localhost` önizlemesini kalıcı adres olarak önerme. Denklemler için internet gerekir (MathJax CDN).
- Slaytlarda sayfa açılınca sol menü açık gelir ve ilk bölümün (Kur'an) boş slaytı gösterilir; bölüm slaytlarında yazı yoktur, adları yalnız menüde görünür; menü ☰ ile açılıp kapanır (`sablonlar/menu.html`, `sablonlar/stil.css`).
- **Basit güncelleme isteklerinde hızlı ol:** günlük dalda çalış, önizlemeyi güncelle, birleştirme isteği açma; yalnız isteneni değiştir; tek komutla üret (site: `python araclar/vt_derle.py && python araclar/site_uret.py`; slayt: `python araclar/slayt_uret.py --mana` ardından `quarto render ciktilar/slaytlar.qmd --to revealjs`); ekran görüntüsü veya ek sınama turu yapma (bunlar yalnız davranışı değiştiren/riskli değişikliklerde ya da istenince); istenmeyen ek değişiklik yapma, gerekirse tek satırla sor; kısa cevap ver.

## Kart kuralları

- **Dosya adı = id'nin tür öneki sonrası:** `yasa.larmor` → `kartlar/yasa/larmor.yaml`; `ayet.mulk.3-4` → `kartlar/ayet/mulk.3-4.yaml`.
- id ve dosya adlarında yalnızca küçük harf, rakam, `-` (ayetlerde ayrıca `.`). Kart içeriğinde Türkçe karakter serbest. Bütün dosyalar UTF-8.
- Yeni kart her zaman `sablonlar/yeni-<tur>.yaml` kopyalanarak başlar.
- `ad` ve `oz` iki dilli: `tr` zorunlu, `en` yazılmalı. `oz` **tek cümle**.
- Durum akışı: `taslak` → `incelemede` → `onayli`. Açık `dogrulama_notlari` varken kart `onayli` olamaz.
- Yasalar arası ilişkiler (türetilme, aynı kalıp) kartta değil, `baglantilar/` altında tutulur.
- Ayet kartı slaytında yalnız Arapça metin ve Diyanet meali (sonunda "(Tûr 52:1-8)") var; vurgular ikisinde aynı renktedir (K-027). Başlık, taslak rozeti, besmele ve kelimeler yok; kartın adı yalnız menüde; öz, kelimeler ve künye konuşmacı notunda. Taşan kartın gövdesi tarayıcıda küçültülerek sığdırılır (`sablonlar/sigdir.html`).
- Slayt yasa kartında öz, denklem, kullanım ve sınır gösterir; `calisma_prensibi` konuşmacı notuna gider. Slayta sığmayacak ayrıntıyı nota yaz, öze değil.

**Türe özgü:**

- **Ayet:** Arapça metin karta **asla elle yazılmaz**; quran.ai'dan (`fetch_quran`, `ar-uthmani-hafs`) alınıp `kaynaklar/kuran-metni.yaml` önbelleğine olduğu gibi aktarılır, slaytlar oradan çeker (K-017). Yeni ayet kartından sonra `dogrula.py` eksikleri fetch_quran biçiminde listeler; onları al ve ekle. Tek meal Diyanet'tir: kartta yalnız `meal: {kaynak: tr-diyanet}`; metni önbellekten gelir (K-027). Tefsir yalnız **Risale-i Nur**'dur (K-044): incelemeye gönderilmeden en az bir Risale tefsir notu dolu olmalı (`kaynak: Risale-i Nur (e-Risale)`, kısa `not`, ayetin anlatıldığı yerin `metin_id`'si; eklentide `find_ayah` → bağlamında oku → `cite`). Risale ayeti birkaç yerde anlatıyorsa her yer ayrı not olur; ayete değinmiyorsa not bunu söyler. Klasik tefsir (`fetch_tafsir`) kullanılmaz.
  - Grup `konu` etiketinden gelir: `tefekkür`, `akıl`, `nazar` veya `kasem` (bkz. K-012; kalıp taraması K-069 ile bırakıldı, etiketler gruplama için kalır); bunlara girmeyen ayetler "RisoNur" grubundadır. Yemin kartında `anahtar_kelimeler` yalnız yemin edilen şeyleri içerir; yemin edilenin kategorisi ek `konu` etiketidir (adlar `notlar/ayet-derlemesi.md` içinde).
  - Allah'ın yemini ve Peygamber'e "de ki" diye emredilen yemin alınır; kıssada aktarılan kişilerin yeminleri alınmaz (`notlar/ayet-derlemesi.md`).
  - `vurgu`: yemin edilen veya bakılması istenen şeyler (K-013, K-027). Her öğe `meal` (Diyanet mealinde aynen geçen ifade) ve `arapca` (aynı şeyi anlatan Arapça kelimeler: `sure:ayet:kelime` veya `sure:ayet:ilk-son`; kelime sırası `kaynaklar/kuran-metni.yaml` metninde boşluklardan bölünerek, harfsiz durak/secde işaretleri sayılmadan) taşır; ikisi aynı renkte gösterilir. Kelimeleri bulmak için `ortak.arapca_kelimeler` ile ayetin kelimelerini numaralı yazdır; Arapça metni karta yazma. Emin olmadığın eşlemede `fetch_word_morphology` ile kelimenin anlamına bak. Yeni ayet kartında doldur.
  - Kullanıcı bir ayeti çıkarmak isterse kartını `ayet_cikar.py` ile sil; çıkarılanlar için liste veya kayıt tutulmaz.
  - **Derleme kartı (K-047):** farklı yerlerdeki ayetleri bir başlıkta toplar; kendi `sure`/`ayetler`/`yapi` alanı olmaz, ayetler `vecheler[].ayet_yerleri`nde (sure, aralık, isteğe bağlı `vurgu`), Risale tefsir notu her veçhede. Kur'an'ın andığı peygamber mucizeleri `ayet.mucizeler` ("Mucizeler") kartındadır: her mucize bir veçhe; Risale onu Yirminci Söz'ün İkinci Makamı'nda açıklar. Bu kartın adı dışında "mucize" ayrı bir tür ya da başlık olarak kullanılmaz; teknoloji ufku alanı yoktur (K-047).
- **Hadis (K-046):** Risale'nin açıkladığı hadis kart olur (`kartlar/hadis/`, şablon `yeni-hadis.yaml`): kısa ad, tek cümlelik öz (Risale'nin açıklaması), `risale_yeri` (eser, bölüm, `metin_id`), `risale_kaynagi` (e-Risale dipnotundaki kaynak, eklentinin `source` alanından olduğu gibi), `sunnah` (sunnah.com kimliği; bilinmiyorsa `null`). Hadis metni karta yazılmaz, sıhhat hükmü verilmez (K-024). Tema kartında kimlikler misâl yerinde: `{bolum: 'Birinci Misâl', metin_id: ..., sunnah: [bukhari:3572, muslim:2279c]}` (K-062); anahtar beklenmez: sunnah.com sayfası açılır, ravi ve hâdise misâlle karşılaştırılır, numara "Reference" satırından harf ekiyle yazılır; uyuşmayan ya da biçimi belirsiz kayıt (birleşik numara, Muvatta) ve sonraki derlemelerin (Mişkât gibi) kimlikleri yazılmaz, doğrulama notu düşülür. Geçerken anılan hadis kart olmaz (K-069).
  - **Tema kartları (K-038, K-039, K-047):** Ondokuzuncu Mektûb'un (Mu'cizât-ı Ahmediye) rivayetleri temaya göre tek kartta toplanır (ör. `hadis.agaclar`, `hadis.su`); ad kısa konu adıdır. `risale_yeri`: eser "Mektubat", bölüm "Ondokuzuncu Mektûb › Mu'cizât-ı Ahmediye › … İşâret", `metin_id` İşâret'in girişi. Çeşitler `vecheler` alanında: kısa ad, tek cümlelik öz, `yerler` (Misâl adı ve cümle kimliği; bir misal birden çok veçheye girebilir). Öz ve veçhe özü çok kısa; sitede yerler kısaltılır ("Misâl 1–3, 5", `ortak.yer_ozeti`). Mu'cizât-ı Ahmediye'nin İşâretleri dokuz kartta (K-039; maddi olgusu olmayan Gaybî haberler ile Ölüler-cinler-melekler K-050 ile silindi); Onyedinci İşâret (Zât'ın kendisi) kart yapılmaz (danışman kararı). Risale'nin bu yerde andığı ayetler `kuran_atiflari`nda.
- **Risale yapısı (K-065, K-067, şablon `yeni-risale.yaml`):** `maksad: [{maksadlar, ifade, metin_id}]` ya da `maksad_notu` (K-067); `hakikat: {metin, metin_id, esma}` (birebir; isim bağlamdan: cümle → paragraf → bölüm); `temsiller: [{id, ad, tur: beseri|fiziksel, metin, metin_id, cozum, cozum_id, esleme: [{temsilde, hakikatte, metin_id}], esma, olgular}]` (`cozum`: metnin temsili hakikate uyguladığı yer, "İşte", "Öyle de"; `olgular`: aynı düzeyin olgu atıflarındaki kimlikler; fiziksel temsil en az bir olgu anar ve olgusu `rol: ornek`); `olgular` (atıflar, değişmedi); veçheler aynı üçlüyle: `vecheler: [{id, ad, hakikat, temsiller, olgular}]`. Metnin saydığı öğeler ("on beş dil", yedi madde) `hakikat.parcalar`a: hakikat metninden birebir ve sırayla parçalar (en az iki); kendi hakikati, temsili ya da olgusu olan bölüm veçhe olur. Rol: "Nasıl ki ... öyle de" diye yalnız benzetilen olgu `ornek`, metnin "Mâdem ... elbette" diye işleyişinden hüküm çıkardığı olgu `dayanak`. Bütün metin, çözüm ve ifadeler eklentiden birebir, `cite` ile denetlenir. Bütün kartlar bu yapıda; eski alanlar (`orijinal_ifade`, `temsil`, `hakikat.aciklama`, veçhe `metin`) kaldırıldı. Sitede kart üç sütunda (boş temsil ya da olgu sütunu çizilmez; olgusu olmayan hakikatler Durum sayfasında listelenir), veçheler kapalı gelir; veritabanında `temsil`, `temsil_esleme`, `temsil_olgu`, `esma_hakikat`.
- **Risale (K-045, K-070):** kart birimi **hakikattir** (hakikat, sır, düstur, kanun): taranan bölüm başına bir kart; ayrı kart yalnız kendi temsili olan yeni bir hakikat için açılır; temsili ve olgusu olmayan sayılan öğeler veçhe değil `parcalar` olur; aynı hakikati anlatan yerler tek kartta toplanır; taramada mevcut bir kartın hakikatine rastlanırsa yeni kart açılmaz, yer o kartın `yerler` alanına eklenir. Öz tek ve kısa cümle; veçheler (K-032) kendi cümlelerinden birebir parça ve `metin_id` taşıyabilir. Metnin bu hakikati anlatırken andığı ayetler `kuran_atiflari`nda (sure, ayet, `metin_id`); metinde temsil ya da örnek olarak geçen fiziksel olgular `olgular`da (olgu sözlüğündeki kimlik, `metin_id`, `ozellik`, `rol`; K-049, K-051): Olgular sayfasında toplanır, bilim kanadının yasa sırasını besler; Faz 2'de olgudan yasaya bağ kurulur. Kart, bölümün özlü hakikati ve temsili için açılır; olgu şart değildir (K-067). Kart açılmayan bir bölümde geçen olgu yerleri olgu sözlüğüne yazılır (K-051). Taramanın kaydı `notlar/risale-taramasi.md`'de (bölüm, çıkan kartlar, kartsız olgu yerleri, atıfta kalan ayetler); Sözler'in Fihrist'i yol haritası olarak okunur, alıntı metnin kendisinden yapılır.
  - Metnin vurguladığı maddi olgular `olgular`da (K-049; eski serbest liste K-045 sözlüğe taşındı).
  - **Ayet kartı ölçütü (K-069, K-070):** Risale'nin bir bölümü ayetle açılıyorsa ya da ayeti açıkça tefsir ediyorsa ayet kartı açılır (tefsir notu o yerdir); geçerken, bir suâlin ya da delilin içinde anılan ayet yalnız `kuran_atiflari`nda kalır. Aynı ayet birçok yerde anlatılıyorsa kart tektir, Risale notları çoğalır. Hafif kart (K-070): tefsir notu ve vurgu; aynı yeri anlatan Risale kartı varsa olgular orada yazılır, ayet kartında tekrar edilmez (site o kartı tefsir notunun cümle aralığından bulup "Risale kartı" diye gösterir).
  - `temsil` (fiziksel örnek) ile `hakikat` (anlatılan mana) ayrı alanlardır. Onay için `orijinal_ifade` ve `yer.metin_id` zorunlu; Risale'de yer bilgisi e-Risale cümle kimliğidir, sayfa ve baskı istenmez (K-043).
  - Metnin geniş bir hakikati birçok veçheyle anlattığı yerde (ör. Onbeşinci Şuâ'daki "on beş dil") tek cümlelik özetle daraltma: cümlenin tamamını `orijinal_ifade`'ye birebir taşı, her veçheyi `vecheler` alanına ayrı öğe olarak yaz (K-032): `id` (kart içinde tekil), `ad` (metnin kelimesiyle), `metin` (orijinal ifadeden birebir parça, metindeki sırayla). Doğrulayıcı parçaların metinde birebir ve sırayla geçtiğini denetler. Veçhelere bölüş ekip okumasıdır; metin numaralamıyorsa doğrulama notu düş. Hakikati mümkünse metnin kendi sözüyle (`dayanak: kaynak_metin`) yaz.

## Bağlantı kuralları

**Bağlantı aşaması henüz açılmadı (K-040).** Kartlar tamamlanana kadar bağlantı ekleme ve önerme; kartta bir bağ gözüne çarparsa `notlar/baglanti-onerileri.md`'ye not düş. Keşif adayları yalnız Faz 2 için listelenir. Aşağıdaki kurallar Faz 2'de uygulanır.

Türler `sema/baglanti_turleri.yaml` dosyasında: `ayni_kalip`, `turetilir`, `dikkat_ceker`, `temsil_olarak_kullanir`, `tefsir_eder`, `ornekler`, `adeti_asar` (hadis ya da ayet → yasa), `anlatir` (ayet → hadis, K-026, K-047).

- **`ispatlar` ve `onceden_haber_verir` türleri bilerek dışlandı (K-003).** Bunları ekleme, önerme, eşdeğerini başka adla kurma.
- Her bağlantıda `kuran` alanı ilişkiyi kimin kurduğunu söyler: `kaynak_metin`, `klasik_tefsir` veya `ekip_yorumu`. Slaytta görünür. Kendi önerdiğin her bağlantı `ekip_yorumu`dur.
- `temsil_olarak_kullanir` ve `tefsir_eder` yalnızca `kaynak_metin` ile kurulabilir. `anlatir` yalnızca `kaynak_metin` (ayet hadisin anlattığı hâdiseyi açıkça anlatıyor) veya `klasik_tefsir` (dayanakta eser ve baskı kimliği) ile kurulur; ekip yorumuyla kurulmaz. Ayet, hadis kartının `kuran_atiflari` alanında da olmalı.
- Yasa ile yasa dışı bir kart arasındaki bağlantı, biri `bilim`, biri `ilahiyat` veya `risale` alanından iki hakem onayı olmadan onaylı sayılmaz (K-006).
- Zayıf bir bağı silmek yerine `guven: dusuk` ile işaretle ve `not` alanına gerekçesini yaz.

## Doğruluk ilkeleri (en önemli bölüm)

Bu projenin değeri, her bilginin nereden geldiğinin belli olmasına dayanır. Bu yüzden:

- **Uydurma.** Risale'den alıntı, eser/bölüm/sayfa bilgisi, tefsir görüşü, hadis kaynağı veya sıhhat hükmü, makale cilt/sayfa bilgisi **bilmiyorsan yazma**. Alanı `null` bırak ve `dogrulama_notlari` listesine ne yapılması gerektiğini ekle.
- **Arapça metin yazma.** Ayet metni yalnız quran.ai'dan gelir: önce grounding kurallarını oku (`quran_ai:grounding-rules` becerisi; onayı `grounding_nonce` olarak ver), sonra `fetch_quran`. Önbelleğe aktarırken metne dokunma; uzun ayetlerde ikinci bir alımla karşılaştırıp doğrula.
- **Hadis metni yalnız sunnah.com'dan (K-024).** Kartta yalnız kimlik yazılır (`sunnah: bukhari:3583`; tema kartında misâl yerinde liste, K-062); metin, bab ve dereceler `araclar/hadis_al.py` ile `kaynaklar/hadis-metni.yaml`'a olduğu gibi gelir. Hadis metni, numarası veya derecesi hafızadan yazılmaz; kimliği bilmiyorsan alanı `null` bırak ve doğrulama notu düş. Derece anılırken derecelendirenin adı da anılır (sunnah.com verisi). Sıhhat hükmünü kendin verme. API anahtarı (`SUNNAH_API_KEY`) depoya, kodlara veya çıktılara yazılmaz; oturumda yoksa `hadis_al.py --liste` ile eksikleri listele ve kullanıcıya bırak. Koleksiyonların tamamı depoya ve yayınlanan veritabanına konmaz (sunnah.com şartı).
- **Meal için de quran.ai (K-017); tefsir yalnız Risale-i Nur (K-044).** Tefsir notu Risale'nin ayeti anlattığı yerin kısa ve sadık özetidir; yorum ayrı yazılır. Projenin Türkçe meali Diyanet'tir (K-025): `fetch_translation` ile `tr-diyanet` baskısından alınır ve `kaynaklar/meal-diyanet.yaml`'a olduğu gibi aktarılır (yeni ayet kartından sonra `dogrula.py` eksikleri listeler; uzunları ikinci alımla doğrula). Bu baskı bağlı ayetleri tek cümleyle çevirip her ayete yazar; dosyada YAML çapası kullanılır, gösterimde tekrar bir kez yazılır (`ortak.aralik_metni`). Kartın `meal.metin` alanına Diyanet meali konacaksa `meal.kaynak: tr-diyanet`.
- **Risale metni yalnız Risale-i Nur eklentisiyle (K-014).** Arama (`semantic_search` / `search`) → bağlamında okuma (`get_passage` / `read_section`; metin başka bir yere gönderiyorsa orası da okunur) → kartta göstereceğin her alıntıyla `cite`. Alıntı birebir kopyalanır; kaynak "e-Risale" olarak anılır (kaynakça anahtarı `erisale`). Cümle kimliği (veya `ilk..son` aralığı) `metin_id` alanına yazılır: risale kartında `yer`, `temsil`, `hakikat`; hadis kartında `risale_yeri` ve veçhe `yerler`i; ayet kartının tefsir notunda `metin_id`; Risale'ye dayanan bağlantıda bağlantının kendisi (K-016). Onaylı kartta zorunlu; doğrulayıcı denetler. Eklentinin araçları oturumda yoksa Risale alanlarını doldurma; doğrulama notu düş.
- **Kartı `onayli` yapma.** Onay, hakem incelemesinden sonra kullanıcının kararıdır. Sen en fazla `incelemede` önerebilirsin.
- **`tefekkur_notu` yazarken** `durum: taslak` ve `yazan: ekip` kullan; mana katmanını bilim alanlarına karıştırma.
- Bir bilimsel değeri (sabit, sayısal sonuç) yazdığında kaynağını `kaynaklar` alanına ekle; emin değilsen doğrulama notu düş.
- Kendi çevirini meal olarak yazma; projede tek meal Diyanet'tir (K-027).

## Şema değişiklikleri

Şemayı değiştirmeden önce kullanıcıya sor. Değişiklik kabul edilirse sırayla:

1. `sema/` altındaki ilgili dosyayı güncelle,
2. `sablonlar/yeni-<tur>.yaml` şablonunu ve etkilenen kartları uyarla,
3. `araclar/slayt_uret.py` içindeki `ETIKET` sözlüğüne yeni değerlerin okunur adlarını ekle,
4. `notlar/karar-gunlugu.md` dosyasına numaralı bir kayıt (K-0xx, tarih, karar, gerekçe, kim) ekle,
5. `python araclar/dogrula.py` temiz geçmeli.

## Ortam notları

- Günlük çalışma ekip üyelerinin **kendi Windows bilgisayarlarında**. Ağır işler (yerel dil modeli, anlamsal arama, korpus işleme, animasyon) üniversitedeki **Windows Server 2022** sunucusunda yapılır; ortak ham veri `D:\nizam\veri` altında ve `NIZAM_VERI` ortam değişkeniyle bulunur.
- Python her yerde UTF-8 okumalı: kodda dosya açarken daima `encoding="utf-8"` kullan (sistemde `PYTHONUTF8=1` da ayarlı olmalı). Türkçe Windows'un varsayılan kod sayfası cp1254'tür.
- **YAML tuzakları:** `yes/no/on/off` evet/hayır olarak okunur; bu yüzden ayet kartında sure numarası alanının adı `numara` (K-007). Tarihleri tırnak içinde yaz: `'2026-12-03'`. Ayet numaralarını tırnakla yaz: `ayet: '12'`.
- vLLM Windows'ta çalışmaz; yerel dil modelleri için Ollama kullanılıyor.
- **Bulut ortamı:** `veri/` ve `ciktilar/` git'e girmez; Arapça metin depodaki önbellekten (`kaynaklar/kuran-metni.yaml`, quran.ai) geldiği için ham veri gerekmez. Siteyi GitHub derler ve yayınlar (`.github/workflows/site.yml`, K-020, K-030: https://mfatihtalu.github.io/sanattaki-intizam/); yerelde `vt_derle.py` ve `site_uret.py` yeter. Slayt derlemek için Quarto gerekir.
- Git: `main` dalına doğrudan gönderim yapma. **Gün içindeki bütün güncellemeler tek bir günlük dalda toplanır** (`gunluk/YYYY-AA-GG`): her güncellemeden sonra o dala commit ve push, kullanıcıya önizleme artifact'i güncellenir; her güncelleme için ayrı birleştirme isteği açılmaz. Birleştirme isteği **yalnız kullanıcı söylediğinde** açılıp birleştirilir; kendiliğinden ya da zamanlanmış olarak birleştirme yapılmaz (danışmanın isteği, 2026-12-08). Büyük ve ayrı tutulması gereken işler (şema, araç) yine kendi dalında yapılabilir, ama birleştirme kullanıcının sözünü bekler.

## Mevcut durum ve sıradaki işler

**Faz 1 (şimdi): Maddi ve Manevi kartların inşası (K-040).** Pilot "MR ve kudret sırları" dört alanı küçük bir örnekle dikey kesip şemayı sınadı; şimdi kartlar çoğaltılıyor. Bağlantılar Faz 2'de.

Sayılar ve tam listeler Durum sayfasındadır; bu bölüm her taramada güncellenmez, yalnız "sıradaki" satırları değişir (K-070).

Mevcut kartlar (`ayet.fatiha.1` ve `risale.besmele-sirlari` onaylı, ötekiler `taslak`):

- Yasa (19): MR pilotu `yasa.larmor`, `yasa.boltzmann-dagilimi`, `yasa.manyetik-rezonans`, `yasa.bloch-denklemleri`, `yasa.faraday-induksiyon`, `yasa.maxwell-denklemleri` (öğrenci); `yasa.suyun-donarken-genlesmesi` (danışman; itaat sırrının temsili); fiziğin temel yasaları (K-036, danışman açtı, öğrenci gözden geçirecek): Newton'un üç yasası, evrensel kütle çekimi, enerjinin korunumu, termodinamiğin ikinci yasası, Coulomb, Ohm, Snell, Hooke, Arşimet, Kepler. Her birinin sade canlı görseli var.
- Ayet (K-069 ile Risale'nin anmadığı dokuz kart çıktı): hiç bakmaz mısınız ve üzerine yemin edilenlerden Risale'nin açıkladıkları, Risale'nin tefsir ettiği ayetler ("RisoNur" grubu: Yâsîn 38, Rahmân 7-9; Birinci Söz'den Fâtiha 1 (onaylı), Rûm 22; Dokuzuncu Söz'den Rûm 17-18; Onuncu Söz'den Rûm 50, nazar grubunda; Onuncu Söz'ün Zeyli'nden Yâsîn 77-83, Tekvîr 1, Tekvîr 10) ve derleme kartı `ayet.mucizeler` ("Mucizeler"; bir veçhe: Hz. Süleyman'ın rüzgârla yolculuğu, Sebe 12; K-047). Meal Diyanet; vurgular mealde ve Arapçada aynı renkte (K-027); Risale tefsir notu (K-044, K-064): her kartta Risale'nin ayeti anlattığı yer yazılı, Mucizeler kartında veçhelerde. Risale'nin anmadığı dokuz kart (Âdiyât, Beled, Duhâ, İnşikâk, Müddessir, Secde 27, Târık ×2, Zâriyât 7-9) K-069 ile çıkarıldı.
- Hadis (9): Mu'cizât-ı Ahmediye'nin tema kartları (K-038, K-039, K-047): `agaclar` (Dokuzuncu ve Onuncu İşâret), `bereket`, `su`, `taslar-ve-daglar`, `sifa`, `dua`, `hayvanlar`, `korunma`, `irhasat` (Gaybî haberler ile Ölüler-cinler-melekler K-050 ile silindi).
- Risale: `risale.besmele-sirlari` (Birinci Söz ve Ondördüncü Lem'a'nın İkinci Makamı, K-045; köprü düzeninde, K-065: üç beşerî temsil, altı sır veçhe; danışman 2026-12-10'da yeni yapıyı onayladı); İkinci Söz: `iman-nazarinda-dunya` (K-066); Üçüncü Söz: `ibadetin-ticareti` (K-067); Dördüncü Söz: `namazin-kiymeti` (K-067); Beşinci Söz: `iki-vazife`; Altıncı Söz: `emanetin-satisi` (K-066); Yedinci Söz: `iki-tilsim-iki-ilac` (K-066); Sekizinci Söz: `dunyanin-tilsimi` (K-067), `birden-her-sey`; Dokuzuncu Söz: `kainat-saati`; Onuncu Söz: `kainat-nakkassiz-olmaz`, `esma-ahireti-ister`, `bahar-hasri`, `hafiziyet`, `zeval-terhistir`; Onuncu Söz'ün Zeyli: `ahiret-hayatin-esasi`, `erkan-hasre-sehadet`, `hayat-erkani-isbat-eder`, `hasr-bir-anda`, `ahiretin-dunyevi-nazireleri`, `ahiret-dunya-kadar-kati`; kudret sırları (K-035): çatı kartı `risale.kudrete-nisbeten-musavat` ve yedi sır (`nuraniyet`, `seffafiyet`, `mukabele`, `muvazene`, `intizam`, `tecerrud`, `itaat` + `-sirri`), `risale.tohumlardaki-intizam` (K-032); köprü kartları: `cazibe-kanunu` (Otuzüçüncü Söz Yirmibirinci Pencere), `goklerin-sukuneti` (Otuzikinci Söz Birinci Mevkıf Zeyli), `seyyareler` (Üçüncü Mektûb), `kainattaki-mizan` (Otuzuncu Lem'a İkinci Nükte), `dort-yuz-bin-taife` (Otuzüçüncü Söz Üçüncü Pencere)

Hadis, meal, yeni tür (K-024..K-026): hadis kaynağı sunnah.com (kimlikler anahtarsız yazıldı, K-062: dokuz tema kartında 66 tekil kimlik; metin önbelleği boş, API anahtarı bekleniyor), Diyanet meali kart ayetleri için hazır ve slaytlarda/sitede tek meal, `anlatir` türü (K-047'den beri ayet → hadis) ve `ortak_ayet` keşif yöntemi eklendi; henüz `anlatir` bağlantısı yok.

Olgular (K-049, K-050, K-051): her olgu sözlükte bir kez; atıflarda bağlamdan okunan `ozellik`, `rol` ve Esmâ (K-053; ayet ve hadiste isim Risale'nin anlattığı yerden, meal sözünden değil, K-064; Risale kartında hakikatten kalıtım, K-070). Kartsız Risale yerleri Sekizinci–Onuncu Söz'de. Cevşen katmanı (K-054, K-055, K-058): her ismin Cevşen yeri yazılı; Onuncu Söz'ün Zeyli'nden gelen Mürettib, Müdebbir, Mürebbî, Latîf taslak, öteki isimler onaylı (K-060, K-061, K-064, K-065); "Câil" okumaları kaldırıldı (K-058), "kılan" ifadelerinin isimlerini danışman okudu (K-059). Olgusu olmayan eski kartlar silindi (Kalem 1-2, Lokmân 28, Mürselât 1-7, Nâziât 1-5, Sâffât 1-4, Gaybî haberler, Ölüler-cinler-melekler); İtaat sırrı kaldı, olgusu donarken demiri parçalayan su.

Veritabanı ve keşif (K-021..K-023): `ciktilar/nizam.db` (Tanzil tam metin + quran.ai önbelleği, çapraz denetim, kartlar, 28 kavram, bağlantılar, adaylar). İlk adaylar: `ortak_kavram` Larmor ~ manyetik rezonans için `ayni_kalip` öneriyor; `metin_benzerligi` yasalar arasında 7 aday ve mevcut iki `turetilir` bağlantısını yeniden buldu; alanlar arası kelime benzerliği işe yaramıyor (anlamsal yöntem gerekli). Kartların `kavramlar` alanı henüz boş.

Bağlantılar: yok (K-040). Kurulmuş olan 23 bağlantı (2 `turetilir`, 3 pilot, 16 köprü) Faz 2'ye kadar kaldırıldı; `37de226` commit'inde duruyorlar, önerileri `notlar/baglanti-onerileri.md` içinde.

Faz 1'de sıradakiler:

- **Yasa (MR'daki 10-12 yasa):** süperiletkenlik, Biot-Savart, Boltzmann dağılımı ✓, Larmor ✓, rezonans ✓, Bloch denklemleri ve relaksasyon ✓, Faraday indüksiyonu ✓, Fourier dönüşümü, Nyquist-Shannon, Fick yasası ve Einstein difüzyon bağıntısı. Danışmanın açtığı 13 yasa kartını öğrenci gözden geçirir.
- **Risale kartları köprü düzeninde (K-065):** bütün kartlar ✓; Birinci Söz onaylı, ötekiler danışman incelemesini bekliyor. Yeni tarama kartları doğrudan bu yapıda ve maksadıyla açılır.
- **Manevi çekirdekler (K-067) pilotu Birinci–Onuncu Söz ✓:** her Söz'ün özlü hakikati kartta; her kartta maksat (namaz ikinci kat, K-068), İkinci Söz'de `maksad_notu`; nübüvvet ilk kez Onuncu Söz'ün Zeyli'nde (îmânın rükünleri). Danışman pilotu gözden geçirip uygun buldu (2026-12-10). Sıradaki: öteki bölümlere yayma; yeni ikinci kat düğümleri gerekirse danışman kararıyla.
- **Risale taraması (K-045, `notlar/risale-taramasi.md`):** Sözler ✓ Birinci–Otuzüçüncü Söz (Otuzikinci Söz Zeyli ile; Otuzüçüncü Söz `risale.otuz-uc-pencere`) ve Onuncu Söz'ün Zeyli (K-067 ile her Söz'ün özlü hakikati kartta; Onbirinci Söz'den beri K-070 ölçüleriyle); Konferans ve Dua'dan kart çıkmadı (Konferans bir Nur talebesinin konuşması). Sözler bitti; sıradaki Mektubat (Birinci Mektûb'dan).
- **Risale:** kudret sırları ✓ (K-035). Eserler sırları farklı sayıyor: Nokta ve Yirmidokuzuncu Söz şeffafiyet, mukabele, muvazene, intizam, tecerrüd, itaat; Onuncu Söz Hâtimesi nurâniyet, şeffafiyet, intizam, imtisal, muvazene; Yirminci Mektup nurâniyet, şeffafiyet, mukabele, muvazene, intizam, itaat. Yedisinin de kartı var; çatı kartı Üçüncü Esâs'ın üç mes'elesini (zâtiye, melekûtiyet, kanunî) veçhe olarak taşıyor. Adlandırmada "itaat" esas (K-015). Sıradaki: Risale'de başka kanunların taranması.
- **Ayet (K-069):** yeni ayet kartı yalnız Risale taramasında, Risale'nin açıkladığı ayet için açılır (Nur 35, Kamer 49 gibi adaylar tarama o yerlere gelince). Asr ve Bürûc'u Risale açıklıyor; kart olarak kalırlar. Kalıp taraması bırakıldı.
- **Mucizeler kartı (`ayet.mucizeler`):** Yirminci Söz'ün İkinci Makamı ✓ (dokuz veçhe: Hz. Süleyman, Mûsâ, Îsâ, Dâvud, Belkıs'ın tahtı, dağların tesbihi, kuş dili, İbrahim, ta'lim-i esmâ); cin teshiri ve temessül maddi olgu taşımadığından alınmadı.
- **Araç:** Kalıp taraması ve Quranic Arabic Corpus denetimi K-069 ile bırakıldı (`notlar/ayet-derlemesi.md` tarihî kayıt). Ayetin Risale'de anıldığı yerler eklentideki `find_ayah` ile bulunur.

- **Veri:** sunnah.com API anahtarı (kullanıcı ister; hadis kartlarının `sunnah` kimlikleri), anlamsal keşif yöntemi (sunucuda), slaytların veritabanından okuması.

**Faz 2 (sonra): bağlantılar.** Olgu → yasa bağları (K-049; tür adı o zaman kararlaştırılacak; bağ olgunun vurgulanan özelliği üzerinden kurulur, önce `dayanak` olanlar, K-051); yasa-yasa `turetilir` ve `ayni_kalip`; sırlar arası ve sır → yasa (ör. muvazene → terazi/denge, intizam → şeriat-ı fıtriye); `notlar/baglanti-onerileri.md` A–D (A ve B bir kez eklenip K-040 ile kaldırıldı; C yeni yasa kartları: kaldıraç, yansıma, genetik kod; D yasa-yasa, öğrenci); `kapsar` türü kararı; `anlatir` bağlantıları.

**Sistem incelemesi (2026-12-08, K-037):** `notlar/sistem-incelemesi.md`. Karara bağlananlar: hakemler (K-041), tefsir (K-042, K-044: yalnız Risale-i Nur), Risale'de yer bilgisi (K-043). Bekleyenler: ikinci göz kuralı, iş takibi, Manevi kart sayfaları; `kapsar` türü Faz 2'de.

Sonraki fazlar: sistematik derleme (dört alan paralel), bağlantıların iki hakemle doğrulanması ve hakemler arası uyumun ölçülmesi (Cohen's kappa), üç katmanlı slaytlar (bilim / temsil / mana), web atlası, yayınlar.

## Ayrıntı için

- `README.md`: kurallar ve çalışma akışı
- `KURULUM.md`: kurulum (kendi bilgisayar, GitHub, sunucu)
- `notlar/karar-gunlugu.md`: bütün kararlar ve gerekçeleri
- `notlar/ayet-derlemesi.md`: ayet taramasının yöntemi, sayıları, alma/dışlama kuralı
- `notlar/mimari.md`: veri mimarisi, veritabanı tabloları, korpuslar ve lisanslar, keşif döngüsü, açık sorular
- `notlar/sistem-incelemesi.md`: sistem incelemesi, öneriler, karar bekleyenler (K-037)
- `notlar/baglanti-onerileri.md`: dört alan arası bağlantı önerileri (Risale'nin kendi kurduğu köprüler: Lokmân 28, câzibe kanunu, Kâf 6, Tekvîr 15-16, Rahmân 7-9); Faz 2'de kullanılacak (K-040)
