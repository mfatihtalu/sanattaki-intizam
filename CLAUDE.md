# CLAUDE.md — Nizam Atlası

Bu dosya, bu depoda çalışan Claude oturumları için proje özetidir. Kullanıcıyla **Türkçe** konuş.

## Proje

Bir öğretim üyesi (danışman, Bilgisayar Mühendisliği, İnönü Üniversitesi) ve doktora öğrencisinin ortak çalışması. Amaç, dört alanı derleyip anlamlı bir yapıya kavuşturmak ve en özlü görsel slaytlarla anlatmak:

1. **Bilimsel yasalar, kuramlar, teoremler** (temel bilimler ve mühendislik)
2. **Kur'anî hakikatler**: Kur'an'da üzerine yemin edilen, "bakmaz mısınız" diye dikkat çekilen konular
3. **Peygamber mucizeleri**, özellikle Hz. Muhammed'in mucizeleri
4. **Risale-i Nur'da işaret edilen kanunlar** (ör. nuraniyet, şeffafiyet sırları)

Bu katalog ileride bir doktora tezine zemin hazırlayacak. En olası tez yönü: bilimsel ve klasik metinlerden, dil modeli destekli ve uzman doğrulamalı, türü belli bağlantılara dayalı bir bilgi çizgesi inşası.

Danışman beyin MRI segmentasyonu ve registrasyonu üzerinde çalıştı; MR verisinin elde edilme süreci daha önce bir derste incelendi. MR fiziğinin temel kavramlarını uzun uzun açıklamaya gerek yok.

## Çerçeve (danışmanın kararı, K-008)

Kâinat ve Kur'an aynı Zât'ın eserleridir: kâinat kudretinin, Kur'an kelâmının eseri. Biri diğerini tefsir eder; ikisi uyum içindedir. Bilimsel yasalar "şeriat-ı fıtriye"nin (tekvinî şeriat) maddeleridir.

| Alan | Çerçevedeki yeri | Doğrulama ölçütü |
|---|---|---|
| Bilimsel yasa | Şeriat-ı fıtriyenin bilimce keşfedilmiş maddeleri | Deney, matematik, orijinal kaynak |
| Ayet | Kelâm; kâinata bakmaya davet eder | Tefsir usulü: en az iki tefsir |
| Mucize | Hârik-ı âdet; her biri bir teknoloji ufku | Esas kaynaklar: Kur'an, 19. Mektup, 20. Söz İkinci Makam |
| Risale kanunu | Köprü: fiziksel temsille hakikati anlatır | Metinsel tespit: eser, bölüm, sayfa, **baskı** |

Her alan kendi ölçütüyle derlenir; alanlar arası ilişkiler **türü belli bağlantılarla** kurulur.

## Depo yapısı

```
sema/                 # JSON şemaları (ortak, yasa, ayet, mucize, risale, baglanti) + baglanti_turleri.yaml
kartlar/<tur>/        # her kart ayrı YAML; tur ∈ {yasa, ayet, mucize, risale}
baglantilar/          # bağlantı listeleri (ilişkiler kartlarda DEĞİL, burada): yasalar.yaml (yasa-yasa), pilot-mr.yaml (alanlar arası)
kaynaklar/kaynakca.bib, kaynaklar/kuran-metni.yaml (ayetlerin Arapça metni, quran.ai)
sablonlar/            # yeni kart şablonları (yeni-*.yaml) ve slayt stili (stil.css)
araclar/              # ortak.py, dogrula.py, slayt_uret.py, ayet_cikar.py
notlar/               # karar-gunlugu.md, ayet-derlemesi.md
ciktilar/             # üretilen dosyalar (git'e girmez)
veri/                 # ham veri (git'e girmez); ör. veri/qac/ (Quranic Arabic Corpus), PDF'ler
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
```

**Bir değişikliği bitmiş sayma koşulu:** `python araclar/dogrula.py` "✓ Hata yok." demeli.

## Ekip ve iş bölümü

- **Öğrenci** (GitHub: `melikemervetemel`): bilimsel yasalar: `kartlar/yasa/`, yasa-yasa bağlantıları `baglantilar/yasalar.yaml`.
- **Danışman** (GitHub: `mfatihtalu`): ağırlıkla Kur'an, mucize ve Risale: `kartlar/ayet/`, `mucize/`, `risale/`, alanlar arası bağlantılar `baglantilar/pilot-mr.yaml`. Zaman zaman bilimsel kısımda da çalışır: yasa kartı yazar, yasa-yasa bağlantısı ekler veya öğrencinin kartlarını gözden geçirir (K-011).
- Kartın `sorumlu` alanı işi kimin yürüttüğünü gösterir: `doktora-ogrencisi` veya `danisman`. Yeni kartta kullanıcıya göre doldur (git kullanıcısı `mfatihtalu` ise `danisman`); yasa kartı olsa bile danışmanın yazdığı kart `danisman` olur.
- Danışman yasa alanında çalışırken öğrencinin üzerinde çalıştığı bir kartı doğrudan değiştirmek yerine önerisini birleştirme isteğinde yorum olarak bırakır; yeni bir yasa kartına başlamadan öğrencinin aynı yasaya başlamadığı kontrol edilir.
- Ortak depo: `github.com/mfatihtalu/nizam-atlasi` (**herkese açık**, K-020). İçine giren her şey geçmişiyle birlikte görünür: telifli metin (tefsir veya kitap PDF'i, uzun alıntı), parola, kişisel veri depoya konmaz; Risale ve tefsir alıntıları kısa ve kaynaklı kalır. Herkes kendi bilgisayarında çalışır; sunucu yalnız ağır işler içindir.
- Ortak dosyalar (`kaynaklar/kaynakca.bib`, `notlar/karar-gunlugu.md`, `sema/`, `araclar/`) çakışmaya açıktır: kaynakçaya girdi, ilgili alanın bölümüne eklenir; şema ve araç değişikliği ayrı `sema/` veya `arac/` dalında, konuşularak yapılır.

## Slaytlar

- Kullanıcı slaytları `ciktilar/slaytlar.html` dosyasını doğrudan açarak (çift tıklama, `file://`) görür; sunucu gerekmez. Web'deki hâli: https://mfatihtalu.github.io/nizam-atlasi/ (`main`'e her birleştirmede GitHub derleyip yayınlar, K-020). Birleştirme isteğinin önizlemesi: isteğin Checks → Slaytlar → Artifacts. Oturuma bağlı bir `localhost` önizlemesini kalıcı adres olarak önerme. Denklemler için internet gerekir (MathJax CDN).
- Sayfa açılınca sol menü açık gelir ve ilk bölümün (Kur'an) boş slaytı gösterilir; bölüm slaytlarında yazı yoktur, adları yalnız menüde görünür; menü ☰ ile açılıp kapanır (`sablonlar/menu.html`, `sablonlar/stil.css`).
- **Basit güncelleme isteklerinde hızlı ol:** yalnız isteneni değiştir; tek komutla üret ve yalnız HTML'i derle (`python araclar/slayt_uret.py --mana` ardından `quarto render ciktilar/slaytlar.qmd --to revealjs`); ekran görüntüsü veya ek sınama turu yapma (bunlar yalnız davranışı değiştiren/riskli değişikliklerde ya da istenince); istenmeyen ek değişiklik yapma, gerekirse tek satırla sor; kısa cevap ver.

## Kart kuralları

- **Dosya adı = id'nin tür öneki sonrası:** `yasa.larmor` → `kartlar/yasa/larmor.yaml`; `ayet.mulk.3-4` → `kartlar/ayet/mulk.3-4.yaml`.
- id ve dosya adlarında yalnızca küçük harf, rakam, `-` (ayetlerde ayrıca `.`). Kart içeriğinde Türkçe karakter serbest. Bütün dosyalar UTF-8.
- Yeni kart her zaman `sablonlar/yeni-<tur>.yaml` kopyalanarak başlar.
- `ad` ve `oz` iki dilli: `tr` zorunlu, `en` yazılmalı. `oz` **tek cümle**.
- Durum akışı: `taslak` → `incelemede` → `onayli`. Açık `dogrulama_notlari` varken kart `onayli` olamaz.
- Yasalar arası ilişkiler (türetilme, aynı kalıp) kartta değil, `baglantilar/` altında tutulur.
- Ayet kartı slaytında yalnız Arapça metin ve meal (sonunda "(Tûr 52:1-8)") var. Başlık, taslak rozeti, besmele ve kelimeler yok; kartın adı yalnız menüde; öz, kelimeler ve künye konuşmacı notunda. Taşan kartın gövdesi tarayıcıda küçültülerek sığdırılır (`sablonlar/sigdir.html`).
- Slayt yasa kartında öz, denklem, kullanım ve sınır gösterir; `calisma_prensibi` konuşmacı notuna gider. Slayta sığmayacak ayrıntıyı nota yaz, öze değil.

**Türe özgü:**

- **Ayet:** Arapça metin karta **asla elle yazılmaz**; quran.ai'dan (`fetch_quran`, `ar-uthmani-hafs`) alınıp `kaynaklar/kuran-metni.yaml` önbelleğine olduğu gibi aktarılır, slaytlar oradan çeker (K-017). Yeni ayet kartından sonra `dogrula.py` eksikleri fetch_quran biçiminde listeler; onları al ve ekle. Meal kaynağı belirtilir (`diyanet`, `elmalili`, `calisma_meali`...). İncelemeye gönderilmeden en az iki tefsir notu dolu olmalı.
  - Grup `konu` etiketinden gelir: `tefekkür`, `akıl`, `nazar` veya `kasem` (bkz. K-012). Yemin kartında `anahtar_kelimeler` yalnız yemin edilen şeyleri içerir; yemin edilenin kategorisi ek `konu` etiketidir (adlar `notlar/ayet-derlemesi.md` içinde).
  - Allah'ın yemini ve Peygamber'e "de ki" diye emredilen yemin alınır; kıssada aktarılan kişilerin yeminleri alınmaz (`notlar/ayet-derlemesi.md`).
  - `vurgu`: mealde renklendirilecek ifadeler (yemin edilen veya bakılması istenen şeyler), her biri mealde aynen geçmeli ve ayrı renk alır (K-013). Yeni ayet kartında doldur.
  - Kullanıcı bir ayeti çıkarmak isterse kartını `ayet_cikar.py` ile sil; çıkarılanlar için liste veya kayıt tutulmaz.
- **Mucize:** Kur'an atfı veya `risale_yeri` (19. Mektup / 20. Söz İkinci Makam) olmadan kart geçersiz. Her mucize kartında zorunlu `ufuk` (teknoloji ufku) alanı var (K-010):
  - Risale ufku kendisi kuruyorsa (ör. 20. Söz'de Hz. Süleyman'ın rüzgârla yolculuğu → havacılık) `dayanak: kaynak_metin`; onay için kısa birebir `alinti` zorunlu.
  - İlke ekip tarafından bu mucizeye uygulanıyorsa (ör. 19. Mektup'taki mucizelerin çoğu) `dayanak: ekip_yorumu`.
  - 19. Mektup'un andığı rivayetler `rivayetler` alanına işlenir; sıhhat bilgisi onayı engellemez.
- **Risale:** `temsil` (fiziksel örnek) ile `hakikat` (anlatılan mana) ayrı alanlardır. Onay için `orijinal_ifade` ve `yer.baski` zorunlu (sayfa numarası baskıya göre değişir).

## Bağlantı kuralları

Türler `sema/baglanti_turleri.yaml` dosyasında: `ayni_kalip`, `turetilir`, `dikkat_ceker`, `temsil_olarak_kullanir`, `tefsir_eder`, `ornekler`, `adeti_asar`, `ufuk_gosterir`.

- **`ispatlar` ve `onceden_haber_verir` türleri bilerek dışlandı (K-003).** Bunları ekleme, önerme, eşdeğerini başka adla kurma.
- Her bağlantıda `kuran` alanı ilişkiyi kimin kurduğunu söyler: `kaynak_metin`, `klasik_tefsir` veya `ekip_yorumu`. Slaytta görünür. Kendi önerdiğin her bağlantı `ekip_yorumu`dur.
- `temsil_olarak_kullanir` ve `tefsir_eder` yalnızca `kaynak_metin` ile kurulabilir.
- Yasa ile yasa dışı bir kart arasındaki bağlantı, biri `bilim`, biri `ilahiyat` veya `risale` alanından iki hakem onayı olmadan onaylı sayılmaz (K-006).
- Zayıf bir bağı silmek yerine `guven: dusuk` ile işaretle ve `not` alanına gerekçesini yaz.

## Doğruluk ilkeleri (en önemli bölüm)

Bu projenin değeri, her bilginin nereden geldiğinin belli olmasına dayanır. Bu yüzden:

- **Uydurma.** Risale'den alıntı, eser/bölüm/sayfa bilgisi, tefsir görüşü, hadis kaynağı veya sıhhat hükmü, makale cilt/sayfa bilgisi **bilmiyorsan yazma**. Alanı `null` bırak ve `dogrulama_notlari` listesine ne yapılması gerektiğini ekle.
- **Arapça metin yazma.** Ayet metni yalnız quran.ai'dan gelir: önce grounding kurallarını oku (`quran_ai:grounding-rules` becerisi; onayı `grounding_nonce` olarak ver), sonra `fetch_quran`. Önbelleğe aktarırken metne dokunma; uzun ayetlerde ikinci bir alımla karşılaştırıp doğrula. Hadis metni birincil kaynaktan kullanıcı tarafından girilir.
- **Meal ve tefsir için de quran.ai (K-017).** Tefsir notu yazarken `fetch_tafsir` ile pasajı al; notta eseri ve baskı kimliğini (ör. `ar-tabari`, `ar-alrazi`) belirt, özetini metne sadık tut, yorumunu ayrı yaz. Hazır bir Türkçe meal kullanılacaksa `fetch_translation` ile al ve `meal.kaynak` alanına baskı kimliğini yaz.
- **Risale metni yalnız Risale-i Nur eklentisiyle (K-014).** Arama (`semantic_search` / `search`) → bağlamında okuma (`get_passage` / `read_section`; metin başka bir yere gönderiyorsa orası da okunur) → kartta göstereceğin her alıntıyla `cite`. Alıntı birebir kopyalanır; kaynak "e-Risale" olarak anılır (kaynakça anahtarı `erisale`). Cümle kimliği (veya `ilk..son` aralığı) `metin_id` alanına yazılır: risale kartında `yer`, `temsil`, `hakikat`; mucize kartında `risale_yeri`, `ufuk`; Risale'ye dayanan bağlantıda bağlantının kendisi (K-016). Onaylı kartta zorunlu; doğrulayıcı denetler. Eklentinin araçları oturumda yoksa Risale alanlarını doldurma; doğrulama notu düş.
- **Kartı `onayli` yapma.** Onay, hakem incelemesinden sonra kullanıcının kararıdır. Sen en fazla `incelemede` önerebilirsin.
- **`tefekkur_notu` yazarken** `durum: taslak` ve `yazan: ekip` kullan; mana katmanını bilim alanlarına karıştırma.
- Bir bilimsel değeri (sabit, sayısal sonuç) yazdığında kaynağını `kaynaklar` alanına ekle; emin değilsen doğrulama notu düş.
- Çalışma meali yazarsan `kaynak: calisma_meali` olarak işaretle ve Diyanet mealiyle karşılaştırma notu ekle.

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
- **Bulut ortamı:** `veri/` ve `ciktilar/` git'e girmez; Arapça metin depodaki önbellekten (`kaynaklar/kuran-metni.yaml`, quran.ai) geldiği için ham veri gerekmez. Slayt derlemek için ortamda Quarto gerekir; yoksa slaytları GitHub derler ve yayınlar (`.github/workflows/slaytlar.yml`, K-020: https://mfatihtalu.github.io/nizam-atlasi/).
- Git: `main` dalına doğrudan gönderim yapma; her iş için dal aç (`kart/<ad>`, `arac/<ad>`, `sema/<ad>`). Kullanıcı istemedikçe commit veya push yapma.

## Mevcut durum ve sıradaki işler

**Pilot (Faz 1): "MR ve kudret sırları".** Dört alanı küçük bir örnekle dikey kesip şemayı sınıyor.

Mevcut kartlar (hepsi `taslak`):

- Yasa (6): `yasa.larmor`, `yasa.boltzmann-dagilimi`, `yasa.manyetik-rezonans`, `yasa.bloch-denklemleri`, `yasa.faraday-induksiyon`, `yasa.suyun-donarken-genlesmesi` (danışman açtı; itaat sırrının temsili, öğrenci gözden geçirecek)
- Ayet (28), iki grupta: hiç bakmaz mısınız (5, `ayet.mulk.3-4` dahil), üzerine yemin edilenler (23). Mealler `calisma_meali`, tefsir notları boş, mealdeki vurgular dolu (K-013; `notlar/ayet-derlemesi.md`).
- Mucize: `mucize.suleyman-ruzgar`; Risale: `risale.itaat-sirri`

Bağlantılar (hepsi hakem onayı bekliyor): `baglantilar/yasalar.yaml` içinde iki `turetilir` (Larmor → Bloch, manyetik rezonans → Bloch; `ekip_yorumu`); `baglantilar/pilot-mr.yaml` içinde iki `ornekler` (Larmor → itaat sırrı, Larmor → Mülk 3-4; `ekip_yorumu`) ve metnin kendisinin kurduğu ilk bağlantı: itaat sırrı → suyun donarken genleşmesi (`temsil_olarak_kullanir`, `kaynak_metin`).

Pilotu tamamlamak için:

- **Yasa (MR'daki 10-12 yasa):** süperiletkenlik, Biot-Savart, Boltzmann dağılımı ✓, Larmor ✓, rezonans ✓, Bloch denklemleri ve relaksasyon ✓, Faraday indüksiyonu ✓, Fourier dönüşümü, Nyquist-Shannon, Fick yasası ve Einstein difüzyon bağıntısı. Aralarında `turetilir` (iki tane var) ve `ayni_kalip` (henüz yok) bağlantıları.
- **Risale:** kudretin büyük-küçük eşitliğini anlatan altı sır: nuraniyet, şeffafiyet, mukabele, muvazene, intizam, itaat ✓. Altısı Yirmidokuzuncu Söz › İkinci Maksad › Üçüncü Esâs › Üçüncü Mes'ele altındaki Birinci-Altıncı Temsil'de işleniyor (Yirminci Mektup buraya ve Onuncu Söz'ün sonuna gönderiyor). İtaat sırrı kartı metne bağlandı; diğer beşi için kart açılacak. Adlandırmada Sözler ve Mektubat'taki "itaat" esas alınır (K-015); Lem'alar'daki "imtisal" kartta not olarak durur.
- **Ayet:** Nur 35, Rahmân 7-9, Kamer 49, Mülk 3-4 ✓, Gâşiye 17-20 ✓. Davet ve yemin ayetleri ✓ (28 kart); meal karşılaştırması ve tefsir notları bekliyor. Henüz toplanmayan kalıplar: tezekkür, tedebbür, "e lem yerav", "seyrû fi'l-ard", "li kavmin ya'kılûn", örtük yeminler.
- **Mucize:** 20. Söz İkinci Makam'daki mucizeler (ufukları metinde açıkça kurulduğu için en sağlam kartlar); Hz. İsa'nın şifa mucizesi (tıp ufku); Hz. Süleyman ✓ (yer ve ufuk alıntısı metne bağlandı).
- **Araç:** Ayet taraması Claude oturumunda quran.ai'ın `search_quran` ve `fetch_word_concordance` araçlarıyla yapılır; kalıplar ve vav-ı kasem kuralları `notlar/ayet-derlemesi.md` içindedir. Kalan: Quranic Arabic Corpus'un biçimbilimsel etiketleriyle denetim (vav-ı kasem, fiil kökü) ve eksik kalıpların eklenmesi; taramanın kaçırdığı ve yanlış yakaladığı ayetler ölçülür. Öğrencinin ilk bağımsız teknik görevi olarak planlandı.

Sonraki fazlar: sistematik derleme (dört alan paralel), bağlantıların iki hakemle doğrulanması ve hakemler arası uyumun ölçülmesi (Cohen's kappa), üç katmanlı slaytlar (bilim / temsil / mana), web atlası, yayınlar.

## Ayrıntı için

- `README.md`: kurallar ve çalışma akışı
- `KURULUM.md`: kurulum (kendi bilgisayar, GitHub, sunucu)
- `notlar/karar-gunlugu.md`: bütün kararlar ve gerekçeleri
- `notlar/ayet-derlemesi.md`: ayet taramasının yöntemi, sayıları, alma/dışlama kuralı
