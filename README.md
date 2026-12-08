# Sanattaki İntizam

Bilimsel yasalar, Kur'an'da dikkat çekilen hakikatler, Risale-i Nur'un açıkladığı hadisler ve Risale-i Nur'daki kanunlardan oluşan dört alanı, **her birini kendi doğrulama ölçütüyle** derleyip **türü belli bağlantılarla** birbirine bağlayan bir katalog.

Kurulum için: **[KURULUM.md](KURULUM.md)** (kendi bilgisayarınız, GitHub ve sunucu).

## Çerçeve: iki kitap

Kâinat ve Kur'an aynı Zât'ın eserleridir: kâinat kudretinin, Kur'an kelâmının eseri. Biri diğerini tefsir eder; ikisi uyum içindedir. Bilimin keşfettiği yasalar, "şeriat-ı fıtriye"nin (tekvinî şeriat) maddeleridir.

Dört alan bu çerçeveye şöyle yerleşir:

| Alan | Çerçevedeki yeri |
|---|---|
| Bilimsel yasalar | Şeriat-ı fıtriyenin bilimce keşfedilmiş maddeleri |
| Kur'anî hakikatler | Kelâm; kâinata bakmaya davet eder |
| Hadisler | Risale-i Nur'un andığı ve açıkladığı hadisler; Mu'cizât-ı Ahmediye'nin rivayetleri temalara göre toplanır |
| Risale kanunları | İkisi arasında köprü: fiziksel temsillerle hakikati anlatır |

**Hadislerde esas:** Risale-i Nur'daki yer (e-Risale cümle kimliği); hadis metni ve numarası yalnız sunnah.com'dan, sıhhat hükmü verilmez. Kur'an'ın andığı peygamber mucizeleri Ayetler altında tek bir derleme kartında ("Mucizeler") toplanır (K-047).

## Hızlı başlangıç

Günlük çalışma kendi bilgisayarınızda yapılır; sunucu yalnızca ağır işler içindir (bkz. KURULUM.md).

Proje web'de: **https://mfatihtalu.github.io/sanattaki-intizam/** — ana sayfadan **Manevi** bölüme (ayet, hadis, Risale kartları: https://mfatihtalu.github.io/sanattaki-intizam/manevi.html), **Maddi** bölüme (her yasa için canlı görselli bir sayfa ve solda ağaç: https://mfatihtalu.github.io/sanattaki-intizam/maddi/), ilişki haritasına, keşif adaylarına, **Durum** sayfasına (ilerleme ve açık işler: https://mfatihtalu.github.io/sanattaki-intizam/durum.html) ve veritabanına gidilir. `main`'e her birleştirmeden sonra GitHub hepsini kendisi derleyip yayınlar (birkaç dakika sürer; K-020, K-028, K-030, K-031). Slaytlar sitede yayımlanmaz; aşağıdaki komutlarla yerelde üretilir.

Yerelde üretmek için:

```powershell
conda activate nizam
python araclar\dogrula.py                 # kartları ve bağlantıları denetle
python araclar\korpus_indir.py            # dış korpusları indir ve doğrula (bir kez)
python araclar\vt_derle.py                # veritabanı: ciktilar\nizam.db
python araclar\site_uret.py               # web sitesi: ciktilar\index.html, manevi, maddi\, harita, adaylar, durum, veritabani
python araclar\hadis_al.py                # kartların andığı hadisleri sunnah.com'dan al (SUNNAH_API_KEY)
python -m unittest discover -s testler     # testler
python araclar\slayt_uret.py              # ciktilar\slaytlar.qmd üret
python araclar\slayt_uret.py --mana       # tefekkür katmanını da göster
quarto render ciktilar\slaytlar.qmd       # HTML (asıl tasarım) + PowerPoint (düzenlenebilir taslak)
```

## Klasörler

| Klasör | İçerik |
|---|---|
| `sema/` | Dört kart türünün şemaları, bağlantı şeması ve bağlantı türleri |
| `kartlar/yasa`, `ayet`, `hadis`, `risale` | Her kart ayrı bir YAML dosyası |
| `baglantilar/` | Kartlar arası bağlantılar (ilişkiler kartlarda değil, burada tutulur): `yasalar.yaml` yasa-yasa, `pilot-mr.yaml` ve `kopruler.yaml` alanlar arası; Faz 2'ye kadar boş (K-040) |
| `kavramlar/` | Kavram sözlüğü: kartları ortak kavramlar üzerinden birbirine bağlayan düğümler (K-023) |
| `olgular/` | Olgu sözlüğü: ayet, hadis ve Risale'nin vurguladığı maddi olgular; manevi hakikat ile bilimsel yasa arasında köprü (K-049) |
| `adaylar/kararlar.yaml` | Keşif adaylarından reddedilen ve ertelenenler (K-023) |
| `kaynaklar/korpuslar.yaml` | Dış korpusların kaydı: adres, sürüm, lisans, sha256 (K-022) |
| `testler/` | Araçların testleri (`python -m unittest discover -s testler`) |
| `kaynaklar/kaynakca.bib` | Ortak kaynakça (Zotero + Better BibTeX ile dışa aktarım) |
| `sablonlar/` | Yeni kart şablonları ve slayt stili |
| `araclar/` | Doğrulama, korpus indirme, veritabanı, keşif ve slayt betikleri |
| `gorseller/` | Şemalar, çizimler, Manim sahneleri |
| `notlar/` | Karar günlüğü ve toplantı notları |
| `ciktilar/` | Üretilen dosyalar (git'e girmez) |

Ayet kartlarının Arapça metni depodaki `kaynaklar\kuran-metni.yaml` dosyasındadır (quran.ai'dan, K-017). Dış korpuslar (Tanzil'in tam metni, Quranic Arabic Corpus) ve PDF'ler ise **depoya girmez**: `python araclar\korpus_indir.py` onları `veri\korpus\` altına indirir ve sha256 ile doğrular.

- **Kendi bilgisayarınızda** ham veri gerekmez.
- **Sunucuda** bütün ham veri `D:\nizam\veri` altında durur ve `NIZAM_VERI` ortam değişkeniyle bulunur.

## Veri mimarisi

Ayrıntı: **[notlar/mimari.md](notlar/mimari.md)** (K-021, K-022, K-023).

- **Doğruluğun kaynağı git'tir:** kart, kavram, bağlantı ve inceleme kararı YAML dosyasıdır; birleştirme isteğiyle gözden geçirilir.
- **Veritabanı derlenir:** `python araclar\vt_derle.py` bu dosyalardan ve dış korpuslardan `ciktilar\nizam.db` (SQLite) dosyasını baştan kurar; elle değiştirilmez. GitHub her birleştirmede derleyip yayınlar: `https://mfatihtalu.github.io/sanattaki-intizam/nizam.db`.
- **Korpuslar resmi açık kaynaklardan:** sürüm, lisans ve sha256 özetiyle (`kaynaklar\korpuslar.yaml`).
- **Keşif:** yöntemler kartlar arasında bağlantı *adayı* önerir (`ciktilar\adaylar.html`); bir insan inceleyip kabul eder (bağlantı dosyasına `aday` alanıyla) ya da reddeder (`adaylar\kararlar.yaml`). Her yöntemin isabeti ölçülür.

## Kurallar

**Adlandırma**

- Dosya adı = id'nin tür öneki sonrası: `yasa.larmor` → `kartlar/yasa/larmor.yaml`; `ayet.mulk.3-4` → `kartlar/ayet/mulk.3-4.yaml`.
- id'lerde ve dosya adlarında yalnızca küçük harf, rakam ve `-` (Türkçe karakter yok). Kart içeriğinde Türkçe karakter serbest.
- Bütün dosyalar UTF-8.

**YAML tuzakları**

- `yes`, `no`, `on`, `off` kelimelerini anahtar veya tırnaksız değer olarak kullanmayın; YAML bunları evet/hayır olarak okur.
- Tarihleri tırnak içinde yazın: `son_guncelleme: '2026-12-02'`.

**Kart durumu**

`taslak` → `incelemede` → `onayli`

- `dogrulama_notlari` listesi boşalmadan kart `onayli` yapılamaz (doğrulayıcı reddeder).
- Ayet kartı, Risale tefsir notu dolmadan incelemeye gönderilemez (tefsir yalnız Risale-i Nur, K-044).
- Risale kartı, orijinal ifade ve cümle kimliği (`yer.metin_id`) olmadan onaylanamaz (K-043).
- Risale alıntıları Risale-i Nur eklentisiyle bulunur; her alıntının cümle kimliği `metin_id` alanına yazılır (ör. `sozler/29/.../c011`). Onaylı kartta ve hakem onayı almış Risale bağlantısında zorunludur (K-016).
- Arapça metin kartlara elle yazılmaz; Claude quran.ai bağlayıcısından alıp `kaynaklar/kuran-metni.yaml` dosyasına olduğu gibi aktarır, slaytlar oradan çeker (K-017).
- Hadis kartında hadis metni yazılmaz, sıhhat hükmü verilmez; Risale'deki yeri (`risale_yeri.metin_id`) ve varsa sunnah.com kimliği yazılır (K-024, K-046). Risale'nin bir temada topladığı hadisler (ör. Mu'cizât-ı Ahmediye'nin bir İşâret'i) tek kartta, çeşitleri `vecheler` alanında durur (K-047).
- Derleme ayet kartı (`ayet.mucizeler`) farklı surelerdeki ayetleri bir başlıkta toplar: her veçhe kendi ayetleri (`ayet_yerleri`) ve Risale tefsir notuyla (K-047).

**Bağlantılar**

- Her bağlantıda `kuran` alanı ilişkiyi kimin kurduğunu söyler: `kaynak_metin`, `klasik_tefsir` veya `ekip_yorumu`. Slaytlarda bu etiket görünür.
- `ispatlar` ve `onceden_haber_verir` türleri **bilerek dışlanmıştır** (gerekçe: `sema/baglanti_turleri.yaml`).
- Yasa ile yasa dışı bir kart arasındaki bağlantı, biri `bilim`, biri `ilahiyat` veya `risale` alanından **iki hakem onayı** olmadan onaylı sayılmaz.
- Bir keşif adayından doğan bağlantıya `aday: {kimlik, yontem, skor}` yazılır; tür, yön ve dayanak kararı yine insanındır.
- Ayetten hadis kartına `anlatir` bağlantısı yalnız metnin kendisine (`kaynak_metin`) veya tefsire (`klasik_tefsir`) dayanabilir; hadis kartının `kuran_atiflari` alanıyla tutarlı olmalıdır (K-026, K-047).

**Hadis ve meal**

- Hadis kaynağı sunnah.com'dur (K-024). Hadis kartında `sunnah: bukhari:3583` gibi kimlik yazılır (tema kartında misâl yerinde liste: `sunnah: [bukhari:3572, muslim:2279c]`, K-062); metni ve dereceleri `araclar\hadis_al.py` getirir (elle yazılmaz). API anahtarı depoya konmaz.
- Tek meal Diyanet İşleri Başkanlığı'nınkidir (K-025, K-027): kart ayetlerinin meali `kaynaklar\meal-diyanet.yaml` dosyasında (quran.ai, `tr-diyanet`); kartta yalnız `meal: {kaynak: tr-diyanet}` yazılır. Tamamı yalnız yerelde (Tanzil, yayımlanmaz).
- Ayet kartının `vurgu` listesi, yemin edilen veya bakılması istenen şeyleri hem mealde hem Arapçada aynı renkle gösterir: `- meal: 'İncir'` ve `arapca: ['95:1:1']` (sure:ayet:kelime; durak işaretleri sayılmaz).

**Olgular (K-049)**

- Kur'an, hadis ve Risale'deki maddi olgular, dayandıkları manevi hakikatlerle bilimsel yasalar arasında köprüdür. Olgu `olgular/olgular.yaml`'da bir kez tanımlanır; kart `olgular` alanıyla atıf yapar (ayette kelimeler, Risale ve hadiste cümle kimliği). Sitede Olgular sayfası; Faz 2'de olgudan yasaya bağ kurulur. Her atıfta metnin olguda vurguladığı özellik (`ozellik`) ve rolü (`rol`: dayanak | ornek) yazılır; Risale kartı yalnız dayanak olgusu olan hakikate açılır, olgunun yalnız örnek geçtiği yer sözlükte olgunun `yerler`ine yazılır (K-051).

**Esmâ (K-053)**

- Esmâ temel katmandır: her olgu bir isme dayanır. Her olgu atfına ve kartsız yere metnin o bağlamda andığı isim yazılır (`esma`: isimler, birebir ifade ve cümle kimliği; ayette Diyanet mealindeki söz ve Arapça kelimeler). Metin isim anmıyorsa `esma_notu: isim bağlamda anılmıyor`; isim tahmin edilmez. İsim sözlüğü `esmalar/esmalar.yaml`; Risale'nin bir fenni bir isme dayandırdığı yerler orada `fen` alanında. Sitede Esmâ sayfası.
- İsimler Cevşenü'l-Kebîr'den öğrenilir (K-054): her ismin Cevşen'deki yeri sözlükte (`cevsen`: bab, cümle kimliği, ifade); Cevşen bir olguyu ya da olguda görünen işi anıyorsa (ör. "yâ Fâlika'l-habb": taneyi yaran; canlanmada ihyâ → Muhyî, Hayy; K-055) o ifade ve çağırdığı isim olgu sözlüğünde olgunun `cevsen` listesinde.

**Kavramlar**

- Kartlar `kavramlar` alanıyla sözlükteki kavramlara bağlanır (`kavramlar/*.yaml`); sözlükte olmayan kimlik hata verir.
- Sözlükteki `eslesme` satırı, kartların mevcut etiketlerini (yasa kalıbı, ayet konusu...) kavrama kendiliğinden bağlar.
- Bir kavramı iki alandan kartlara bağlamak (ör. bir kalıbın ayet karşılığı) ekip yorumudur; birleştirme isteğinde gerekçesiyle yazılır.

## Çalışma akışı

1. **Her kart bir GitHub "issue"su.** Etiketler: `yasa`, `ayet`, `hadis`, `risale`. Kilometre taşı: `Faz 1 – MR pilotu`.
2. **Dal aç:** `git switch -c kart/larmor`
3. Şablonu kopyala (`sablonlar/yeni-*.yaml`), doldur, `python araclar\dogrula.py` ile denetle.
4. **Gönder ve birleştirme isteği aç (pull request).** GitHub her istekte doğrulamayı otomatik çalıştırır (`.github/workflows/dogrula.yml`); hata varsa istek kırmızı görünür.
5. **İnceleme:** Danışman istek üzerinden satır satır yorum yapar; düzeltmeler aynı dala gönderilir.
6. Onaylanınca birleştirilir ve kartın `durum` alanı güncellenir.
7. **Haftalık toplantı:** Yeni kartlar gözden geçirilir; şema veya sınıflandırma kararları `notlar/karar-gunlugu.md` dosyasına yazılır.

Git kullanmayan bir hakem (ör. ilahiyatçı) için: `slayt_uret.py` ile yalnızca ilgili kartların slaytını üretip PDF olarak gönderin; dönen yorumları kartlara siz işleyin.

## Şemayı değiştirmek

Şema yaşayan bir belgedir; ilk haftalarda değişmesi beklenir. Her değişiklikte:

1. `sema/` altındaki ilgili dosyayı güncelleyin,
2. `sablonlar/` altındaki şablonu ve gerekiyorsa mevcut kartları uyarlayın,
3. `notlar/karar-gunlugu.md` dosyasına gerekçesiyle bir kayıt ekleyin,
4. `python araclar\dogrula.py` temiz geçmeden birleştirmeyin.
