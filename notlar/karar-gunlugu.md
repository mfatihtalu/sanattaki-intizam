# Karar günlüğü

Şema, sınıflandırma ve yöntemle ilgili her karar buraya, gerekçesiyle birlikte yazılır.
Biçim: numara, tarih, karar, gerekçe, kim.

---

**K-001 · 2026-12-02 · Her kart ayrı bir dosya**
Gerekçe: İki kişi aynı anda çalışırken çakışma olmaz; git geçmişi kart bazında okunur.
Kim: başlangıç paketi

**K-002 · 2026-12-02 · İlişkiler kartlarda değil `baglantilar/` altında**
Gerekçe: Her ilişkinin tek bir kaydı olur; kimin kurduğu, güven düzeyi ve hakem onayları ilişkinin kendisine yazılır.
Kim: başlangıç paketi

**K-003 · 2026-12-02 · `ispatlar` ve `onceden_haber_verir` bağlantı türleri dışlandı**
Gerekçe: Bilimsel bulgu metafizik iddiayı ispatlamaz; ayeti dönemin kuramına bağlamak, kuram değişince ayeti zan altında bırakır. Bağlantı türü neyin iddia edildiğini açıkça göstermeli.
Kim: başlangıç paketi

**K-004 · 2026-12-02 · Arapça metin kartlara elle yazılmaz**
Gerekçe: Yazım hatası riskini ortadan kaldırmak ve Tanzil lisansına (metin değiştirilmeden kullanılır) uymak. Metin slayt üretiminde Tanzil dosyasından çekilir.
Kim: başlangıç paketi

**K-005 · 2026-12-02 · Ad ve öz alanları iki dilli (tr zorunlu, en önerilir)**
Gerekçe: Uluslararası yayın için İngilizce gerekecek; sonradan eklemek çok zahmetli.
Kim: başlangıç paketi

**K-006 · 2026-12-02 · Yasa ile yasa dışı kart arasındaki bağlantıya iki hakem**
Gerekçe: Bu bağlantılar iki ayrı doğrulama dilini birleştirir; her iki alandan bir göz gerekir.
Kim: başlangıç paketi

**K-007 · 2026-12-02 · Ayet kartında sure numarası alanının adı `numara`**
Gerekçe: `no` anahtarı YAML'da "hayır" (false) olarak okunuyor.
Kim: başlangıç paketi

**K-008 · 2026-12-03 · Birleştirici çerçeve: iki şeriat**
Kâinat kudretin, Kur'an kelâmın eseridir; ikisi aynı Zât'tandır, birbirini tefsir eder ve uyum içindedir. Bilimsel yasalar şeriat-ı fıtriyenin maddeleri olarak konumlanır (bkz. README, "Çerçeve").
Kim: danışman

**K-009 · 2026-12-03 · Mucizelerde esas kaynaklar: Kur'an, 19. Mektup, 20. Söz İkinci Makam**
Mucize kartı bunlardan en az birine dayanır; doğrulayıcı denetler. 19. Mektup'un andığı rivayetler kartta kaydedilir. Sıhhat bilgisi onayı engellemez, uyarı olarak raporlanır.
Kim: danışman

**K-010 · 2026-12-03 · Her mucize bir teknoloji ufku olarak okunur**
Mucize şemasına zorunlu `ufuk` alanı eklendi (alan, açıklama, dayanak, alıntı). Dayanak ayrımı korunur: Risale'nin kendisinin kurduğu ufuk `kaynak_metin`, ilkenin ekipçe uygulandığı ufuk `ekip_yorumu`. Gerekçe: okuyucu ve hakem, hangi ufkun metnin tespiti, hangisinin ekibin genişletmesi olduğunu görebilmeli.
Kim: danışman

**K-011 · 2026-12-04 · İş bölümü ve bağlantı dosyalarının ayrılması**
Öğrenci bilimsel yasaları (`kartlar/yasa/`) ve yasalar arası bağlantıları (`baglantilar/yasalar.yaml`) yürütür. Danışman ağırlıkla Kur'an, mucize ve Risale kartlarını ve alanlar arası bağlantıları (`baglantilar/pilot-mr.yaml`) yürütür; zaman zaman bilimsel kısımda da çalışır (yasa kartı, yasa-yasa bağlantısı, gözden geçirme). Kartın `sorumlu` alanı işi kimin yürüttüğünü gösterir. İki yasa-yasa bağlantısı `pilot-mr.yaml` dosyasından `yasalar.yaml` dosyasına taşındı; Mülk 3-4 kartının sorumlusu `danisman` yapıldı.
Gerekçe: Her dosyanın bir asıl sahibi olunca iki kişinin aynı dosyada çakışması azalır; danışmanın yasa alanına katkısı da `sorumlu` alanından izlenir.
Kim: danışman

**K-012 · 2026-12-04 · Ayet derlemesi: davet ve yemin grupları**
"Hiç düşünmez / akletmez / bakmaz mısınız" soruları ile yemin ayetleri Tanzil metni üzerinde `araclar/ayet_tara.py` ile tarandı; 104 adaydan 95'i 65 yeni karta girdi (ayrıntı: `notlar/ayet-derlemesi.md`). Kurallar:

- Ayet kartının grubu `konu` etiketinden belirlenir: `tefekkür`, `akıl`, `nazar`, `kasem` (çakışırsa öncelik kasem > tefekkür > akıl > nazar). Slaytta kartlar grup sırasıyla, grup içinde mushaf sırasıyla dizilir.
- Yemin kartlarında `anahtar_kelimeler` yalnız yemin edilen şeyleri içerir; yemin edilenin kategorisi ek `konu` etiketiyle verilir (gök ve gök cisimleri, zaman, insan ve nefs...).
- Alınan: Allah'ın yemini ve Peygamber'e "de ki" diye emredilen yemin. Dışlanan: kıssada aktarılan kişilerin yeminleri (sınır vakası olan Hz. İbrahim'in Enbiyâ 57'deki yemini de danışmanın kararıyla dışarıda) ve soruyu Firavun'un sorduğu Zuhruf 51.
- Besmele ayet metninden ayrılıp slaytta ayrı gösterilir; Tanzil metni değiştirilmez.

Gerekçe: Seçim ölçütü açık olsun; hangi ayetin neden alındığı veya alınmadığı hakemce denetlenebilsin.
Kim: danışman

**K-013 · 2026-12-05 · Ayet kartına `vurgu` alanı: mealde renklendirilen ifadeler**
Ayet şemasına isteğe bağlı `vurgu` listesi eklendi: mealde yemin edilen veya bakılması istenen şeyleri gösteren ifadeler. Slaytta her ifade sırasıyla ayrı renk alır (8 renk). İfade mealde kelime sınırında aynen geçmeli; geçmiyorsa veya başka bir vurgunun içinde kalıyorsa `dogrula.py` hata verir. 28 ayet kartının vurguları dolduruldu (ekip yorumu; tefsirle karşılaştırılırken gözden geçirilecek).
Gerekçe: Yemin edilen ve nazar çekilen şeyler slaytta bir bakışta görünsün. Arapça kelime ile meal arasındaki eşleştirme (kelime sırası) şimdilik yapılmadı.
Kim: danışman

**K-014 · 2026-12-06 · Risale içeriği Risale-i Nur eklentisiyle aranır ve alıntılanır**
Risale kartlarındaki alıntı, yer ve temsil bilgileri hafızadan değil, Risale-i Nur eklentisiyle (Claude bağlayıcısı) bulunur: arama → bağlamında okuma → kaynak doğrulama aracıyla birebir kontrol. Kaynak "e-Risale" olarak anılır (eklentinin izin şartı; kaynakça anahtarı `erisale`). Eklentinin değişmeyen cümle kimlikleri kartlarda şimdilik YAML yorumu olarak tutulur (`# metin_id: ...`); bunun için şemaya ayrı bir `metin_id` alanı eklenmesi önerisi onay bekliyor. İlk uygulamada: altı sırrın yeri bulundu (Yirmidokuzuncu Söz, İkinci Maksad, Üçüncü Esâs, Üçüncü Mes'ele, altı temsil); imtisal sırrı ve Hz. Süleyman kartları metne bağlandı; Risale'nin itaat sırrına temsil olarak suyun donarken genleşmesini kullandığı görüldü ve ilk `temsil_olarak_kullanir` (kaynak_metin) bağlantısı kuruldu.
Gerekçe: Alıntı ve yer bilgisinin her zaman yeniden doğrulanabilmesi; projenin doğruluk ilkesi.
Kim: danışman

**K-015 · 2026-12-06 · Sırrın adı: "itaat"**
Altı sırdan altıncısı kartlarda "itaat sırrı" olarak adlandırılır; kart kimliği `risale.imtisal-sirri` → `risale.itaat-sirri` oldu ve bağlantılar güncellendi. Yirmi Dokuzuncu Lem'a'daki "imtisal" adı kartta not olarak durur.
Gerekçe: Sırrın temsille işlendiği Yirmidokuzuncu Söz ve okuru oraya gönderen Yirminci Mektup "İtâat sırrı" diyor.
Kim: danışman

**K-016 · 2026-12-06 · `metin_id` alanı: Risale alıntılarının cümle kimliği**
Risale-i Nur eklentisinin değişmeyen cümle kimlikleri (veya `ilk..son` aralıkları) için şemaya `metin_id` alanı eklendi: risale kartında `yer`, `temsil`, `hakikat`; mucize kartında `risale_yeri`, `ufuk`; bağlantılarda bağlantının kendisi. Biçimi şemada denetlenir. Onaylı kartta, metne dayanan her alıntı ve yer için zorunludur; Risale metnine dayanan bağlantıda eksikse uyarı, hakem onayı almışsa hata verilir. K-014'te YAML yorumu olarak tutulan kimlikler alanlara taşındı.
Gerekçe: Her alıntının ve yer bilgisinin, baskı ve sayfa farklarından bağımsız olarak her zaman yeniden doğrulanabilmesi.
Kim: danışman

**K-017 · 2026-12-06 · Kur'an metni, meal ve tefsir için quran.ai bağlayıcısı**
Ayet kartlarının Arapça metni artık Tanzil dosyasından değil, Claude'un Kur'an bağlayıcısından (quran.ai, `fetch_quran`, `ar-uthmani-hafs`) gelir. Bağlayıcı yalnız Claude oturumunda çalıştığı için metin depodaki `kaynaklar/kuran-metni.yaml` önbelleğine olduğu gibi aktarılır; slaytlar ve GitHub'daki otomatik derleme oradan okur. İlk aktarımda 28 kartın 115 ayeti alındı; en uzun 12 ayet ikinci bir alımla karşılaştırıldı ve birebir aynı çıktı. `dogrula.py` önbelleği denetler (geçersiz ayet, Arapça dışı karakter → hata) ve eksik ayetleri fetch_quran'a verilecek biçimde listeler; onaylı kartta eksik ayet hatadır. Tanzil yalnız Kur'an'ı baştan sona tarayan `ayet_tara.py` için isteğe bağlı kalır. Tefsir notları ve hazır mealler için de quran.ai kullanılır (`fetch_tafsir`, `fetch_translation`); notta eser ve baskı kimliği yazılır.
Gerekçe: Arapça metnin her ortamda (bulut, GitHub) aynı ve kaynağı belli olması; Tanzil dosyasını her bilgisayara indirme zorunluluğunun kalkması.
Kim: danışman

**K-018 · 2026-12-06 · Slaytları GitHub derler**
`.github/workflows/slaytlar.yml`: her birleştirmede (main), her birleştirme isteğinde ve elle başlatıldığında kartlar denetlenir, slaytlar üretilir ve Quarto ile HTML'e derlenir. Çıktı, Actions sayfasında "slaytlar" adlı indirilebilir dosya olarak 30 gün saklanır. Depo özel kalır; ücretli plan gerekmez. Herkese açık bir web adresi (GitHub Pages) taslak içerik yüzünden şimdilik kullanılmıyor.
Gerekçe: Slaytların Quarto kurulu olmayan her bilgisayardan görülebilmesi.
Kim: danışman

**K-019 · 2026-12-06 · Tanzil projeden çıkarıldı; Arapça metnin tek kaynağı quran.ai**
Tanzil metnine bağlı her şey depodan kaldırıldı: Tanzil metnini tarayan `araclar/ayet_tara.py`; `araclar/ortak.py` içindeki `tanzil_yolu`, `tanzil_yukle` ve yalnız Tanzil metni için gereken `arapca_sade`, `besmeleyi_ayir` (quran.ai metninde 1. ayete besmele eklenmez); kaynakçadaki `tanzil` girdisi (yerine `quran_ai`); kartlarda, şablonda, şemada ve belgelerde Tanzil'e yapılan atıflar. Ayetlerin Arapça metninin tek kaynağı quran.ai'dır (`fetch_quran`, `ar-uthmani-hafs`; önbellek `kaynaklar/kuran-metni.yaml`, K-017). Ayet taraması Claude oturumunda quran.ai'ın `search_quran` ve `fetch_word_concordance` araçlarıyla yapılır; kalıplar ve vav-ı kasem kuralları `notlar/ayet-derlemesi.md` içinde eksiksiz duruyor. `AYET_SAYILARI` tablosu quran.ai'ın sure bilgisiyle (114 sure, toplam 6236) karşılaştırıldı; fark yok.
Gerekçe: Tek kaynak; Arapça metin her ortamda (kendi bilgisayar, bulut, GitHub) aynı ve kaynağı belli.
Kim: danışman

**K-020 · 2026-12-06 · Depo herkese açık; slaytlar GitHub Pages'te yayınlanır**
Slaytlar `main`'e her birleştirmede derlenip https://mfatihtalu.github.io/nizam-atlasi/ adresinde yayınlanır (`.github/workflows/slaytlar.yml`). Birleştirme isteklerinde yalnız derlenir; önizleme indirilebilir dosya olarak kalır. Ücretsiz Pages için depo herkese açık yapıldı. Sunuma görünür bir "Kaynaklar" slaytı eklendi: Arapça metin quran.ai, Risale metinleri e-Risale, meallerin çalışma meali olduğu ve kartların taslak olduğu belirtilir. Depoya telifli metin, parola ve kişisel veri konmaz.
Gerekçe: Slaytların indirme gerektirmeden, her değişiklikten sonra bir web adresinden görülebilmesi.
Kim: danışman

**K-021 · 2026-12-06 · Veri mimarisi: git + YAML kaynak, derlenen veritabanı**
Proje dört katmana ayrıldı: kaynak (dış korpuslar), bilgi çizgesi (kartlar, kavramlar, bağlantılar), keşif (bağlantı adayları) ve sunum. Doğruluğun kaynağı git'teki YAML dosyalarıdır (birleştirme isteğiyle gözden geçirilir); `araclar/vt_derle.py` bunlardan ve korpuslardan her seferinde baştan bir SQLite veritabanı kurar (`ciktilar/nizam.db`, şema `araclar/vt_sema.sql`). Veritabanı elle değiştirilmez. GitHub her birleştirmede veritabanını derleyip slaytlarla birlikte yayınlar. Araçlara birim testleri eklendi (`testler/`, her istekte çalışır). Ayrıntı: `notlar/mimari.md`.
Gerekçe: Ayet, hadis ve bilimsel hakikat sayısı binlere çıkacak; ilişkilerin sorgulanabilmesi, aranabilmesi ve keşif yöntemlerinin ölçülebilmesi için ilişkisel bir yapı gerekiyor. YAML + git ise iki kişinin gözden geçirerek birlikte yazmasını ve her değişikliğin geçmişini korur.
Kim: danışman (Claude'un önerdiği seçeneklerden)

**K-022 · 2026-12-06 · Korpuslar resmi açık kaynaklardan; Tanzil tam metin olarak döndü**
Dış kaynaklar `kaynaklar/korpuslar.yaml` kaydında tutulur: adres, edinim yolu, lisans, atıf, yayımlanıp yayımlanamayacağı ve sabitlenmiş sha256 özeti. `araclar/korpus_indir.py` bunları `veri/korpus/` altına (sunucuda `D:\nizam\veri\korpus\`) indirir, biçimini denetler ve özet tutmazsa durur. İlk korpuslar: Tanzil Osmanlı imlası (otomatik, CC BY 3.0, birebir), quran.ai önbelleği (depoda) ve Quranic Arabic Corpus 0.4 (e-posta formuyla indirildiği için elle; yayımlanmaz). K-019 kısmen değişti: slaytlardaki Arapça metin yine quran.ai önbelleğinden gelir (K-017), ama Tanzil'in tam metni veritabanına girer (arama, keşif) ve önbellekteki her ayet onunla harf iskeletinde karşılaştırılır (`capraz_denetim` tablosu; fark GitHub'da uyarı olarak görünür). Risale metni korpus olarak alınmaz (açık lisanslı toplu kaynak yok); kısa alıntı ve `metin_id` ile kalır. Hadis ve meal korpusları kaynak kararından sonra eklenecek.
Gerekçe: Danışmanın kararı: veri resmi açık kaynaklardan, otomatik ve tekrarlanabilir biçimde gelsin. İki bağımsız kaynağın karşılaştırılması, Arapça metnin önbelleğe aktarımını sürekli denetler.
Kim: danışman

**K-023 · 2026-12-06 · Kavram katmanı ve keşif adayları**
Şemaya eklendi (isteğe bağlı alanlar, mevcut kartlar değişmedi): kartlara `kavramlar` (kavram kimlikleri), bağlantılara `aday` (bağlantı bir keşif adayından doğduysa kimliği, yöntemi, skoru). Yeni şemalar: `sema/kavram.schema.json` (`kavramlar/*.yaml`) ve `sema/aday_karari.schema.json` (`adaylar/kararlar.yaml`). Kavram sözlüğü mevcut etiketlerden tohumlandı: 13 bilimsel kalıp (yasa `kalip` değerleri) ve 15 ayet konusu (`konu` etiketleri; yazımı farklı aynı etiketler birleşti). Alanlar arası eşleme yapılmadı; o ekip yorumudur. Keşif yöntemleri (`araclar/kesif.py`) yalnız aralarında bağlantı türü tanımlı kart çiftleri için aday üretir, dışlanan türleri (K-003) hiçbir zaman önermez; her aday kanıtını taşır. Kabul edilen aday bağlantı dosyasına, reddedilen veya ertelenen aday `adaylar/kararlar.yaml`'a yazılır; yöntem başına isabet veritabanında ölçülür. İlk iki yöntem: `ortak_kavram` ve `metin_benzerligi`.
Gerekçe: Projenin amaçlarından biri, bilinen ilişkileri kaydetmenin yanında henüz bilinmeyenleri bulmak. Makinenin önerisi ile insanın kararı ayrı tutulursa hem keşif hızlanır hem de her bağlantının kim tarafından, hangi yöntemle önerildiği belli kalır; yöntemlerin isabeti tezde ölçülebilir bir sonuç olur.
Kim: danışman (Claude ile)

**K-024 · 2026-12-07 · Hadis kaynağı: sunnah.com**
Hadislerin kaynağı sunnah.com'dur. Kimlik sunnah.com'un `koleksiyon:numara` biçimidir (ör. `bukhari:3583`; bağlantı `https://sunnah.com/bukhari:3583`). Mucize kartının `rivayetler` listesine isteğe bağlı `sunnah` alanı eklendi (şema). Hadisin Arapça ve İngilizce metni, babı ve dereceleri (derecelendirenin adıyla) sunnah.com API'sinden `araclar/hadis_al.py` ile `kaynaklar/hadis-metni.yaml` önbelleğine olduğu gibi aktarılır; elle yazılmaz. sunnah.com toplu kopyalamayı ve bütün kitapların başka sitelerde yayımını yasaklar, tek tek hadislerin öğretim ve sunum amacıyla alıntılanmasına izin verir: depoya ve yayınlanan veritabanına yalnız kartların andığı hadisler girer; dokuz koleksiyonun tamamı (`sunnah-com` korpusu, `korpus_indir.py`) yalnız yerelde ve sunucuda durur (`yayin: hayir`). API anahtarı github.com/sunnah-com/api üzerinden istenir, `SUNNAH_API_KEY` ortam değişkeninde tutulur ve depoya yazılmaz. sunnah.com'da Türkçe çeviri yok. Veritabanında `hadis`, `hadis_ara` ve `dugum_hadis` tabloları; doğrulayıcı bilinmeyen koleksiyonu hata, önbellekte olmayan hadisi uyarı (onaylı kartta hata) sayar.
Gerekçe: Danışmanın kararı. sunnah.com'un numaralandırması yaygın atıf biçimidir ve API'si derecelendireni belli derecelerle yapılandırılmış veri verir.
Kim: danışman

**K-025 · 2026-12-07 · Türkçe meal: Diyanet İşleri Başkanlığı**
Projenin Türkçe meali Diyanet İşleri Başkanlığı'nın Kur'an-ı Kerim Meâli'dir. Kart ayetlerinin meali quran.ai'dan (`fetch_translation`, baskı `tr-diyanet`) Claude oturumunda alınıp `kaynaklar/meal-diyanet.yaml` önbelleğine olduğu gibi aktarıldı (115 ayet; en uzun 12 ayet ikinci bir alımla karşılaştırıldı, birebir aynı). Bu baskı birbirine bağlı ayetleri tek cümleyle çevirip cümleyi gruptaki her ayete yazar (ör. Saffât 1-4, Zâriyât 1-6, Tûr 1-8, Mürselât 1-7); aralık gösterilirken art arda gelen aynı metin bir kez yazılır (`ortak.aralik_metni`). Mealin tamamı Tanzil'den (`tr.diyanet`) indirilir ama yalnız ticari olmayan kullanıma açık olduğu için yayımlanmaz (`yayin: hayir`); yerelde ve sunucuda Türkçe tam metin arama ve keşif için kullanılır ve quran.ai seçkisiyle karşılaştırılır (aynı baskı mı?). Doğrulayıcı, kartlarda olup önbellekte olmayan ayetleri fetch_translation biçiminde listeler. Slaytlardaki meal şimdilik çalışma meali olarak kaldı.
Gerekçe: Danışmanın kararı. Diyanet meali Türkiye'de başvuru meali; çalışma meallerinin karşılaştırılacağı ortak ölçü.
Kim: danışman

**K-026 · 2026-12-07 · Yeni bağlantı türü: `anlatir` (ayet → mucize)**
Ayet kartından mucize kartına `anlatir` türü eklendi: ayet, mucizeyi anlatır ya da ona işaret eder. Yalnız `kaynak_metin` (ayet mucizeyi açıkça anlatıyor) veya `klasik_tefsir` (ayetin o mucizeye işaret ettiğini tefsir söylüyor; dayanakta eser ve baskı kimliği) ile kurulabilir; ekip yorumuyla kurulamaz. Bunun için bağlantı türlerine `kuran_izinli` (izinli dayanaklar listesi) eklendi. Bağlantı, mucize kartının `kuran_atiflari` alanıyla tutarlı olmalı; ayetler atıflarda yoksa doğrulayıcı uyarır. Keşif katmanına `ortak_ayet` yöntemi eklendi: aynı ayetleri anan kartları önerir; ayet ile mucize çiftinde `anlatir` önerir.
Gerekçe: Danışmanın kararı. Mucizelerin esas kaynaklarından biri Kur'an'dır (K-009); ayet kartı ile mucize kartı arasındaki ilişki çizgede görünmeliydi. Kur'an'la mucize arasındaki bağı ekip yorumuyla kurmak tefsir iddiası olacağı için metin veya tefsir dayanağı şart koşuldu.
Kim: danışman

**K-027 · 2026-12-07 · Tek meal: Diyanet; vurgular Arapçada da aynı renkte**
Projede tek meal vardır: Diyanet İşleri Başkanlığı'nın Kur'an-ı Kerim Meâli (K-025). 28 ayet kartının çalışma meali kaldırıldı. Ayet kartının `meal` alanı artık yalnız `kaynak: tr-diyanet` taşır; metin karta yazılmaz, `kaynaklar/meal-diyanet.yaml` önbelleğinden gelir (şema başka bir kaynağı kabul etmez). Vurgular Diyanet mealine göre yeniden yapıldı ve her vurguya Arapça karşılığı eklendi: `vurgu: [{meal: 'İncir', arapca: ['95:1:1']}]`. Arapça kelime kimliği `sure:ayet:kelime` (veya `ilk-son`); kelime sırası quran.ai metninde, durak işaretleri sayılmadan. Türkçe ifade ile Arapça kelimeler slaytta ve sitede aynı rengi alır. Doğrulayıcı: ifade mealde aynen geçmeli; Arapça kelimeler kartın ayetlerinde ve ayetin kelime sayısı içinde olmalı; bir kelime iki vurguda olamaz. Kartlardaki "çalışma meali Diyanet'le karşılaştırılacak" notları kapatıldı; kaynakçaya `diyanet_meali` eklendi. Arapça–Türkçe eşleme ekip eşlemesidir (Claude, 2026-12-07); kelime kelime meal ve tefsirle gözden geçirilecek.
Gerekçe: Danışmanın kararı: iki meal olmasın. Yemin edilen ve bakılması istenen şeylerin Arapça metindeki yeri de bir bakışta görünsün.
Kim: danışman

**K-028 · 2026-12-07 · Web sitesi yeniden düzenlendi**
https://mfatihtalu.github.io/sanattaki-intizam/ artık slaytlarla açılmıyor; bir ana sayfa var: proje, sayılar ve bütün bölümlere bağlantılar. Sayfalar `araclar/site_uret.py` ile veritabanından (`nizam.db`) üretilir: `index.html` (ana sayfa), `slaytlar.html` (Quarto slaytları; sağ üstte ana sayfaya dönüş), `katalog.html` (bütün kartlar; ayetler renkli Arapça ve Diyanet mealiyle; türe göre süzme ve arama), `harita.html` (kartlar, kavramlar, bağlantılar ve keşif adayları etkileşimli çizgede), `adaylar.html` (+ `adaylar.csv`), `veritabani.html` (indirme, korpuslar ve lisansları, tablolar, örnek sorgular). Aday sayfası `vt_derle.py`'den `site_uret.py`'ye taşındı. GitHub her birleştirmede veritabanını, siteyi ve slaytları derleyip yayınlar.
Gerekçe: Danışman yapılan işleri web'de göremiyordu; veritabanı, keşif adayları ve kartlar tek bir giriş sayfasından gezilebilmeli. Sunum katmanının veritabanından okuması mimarinin (K-021) gereği.
Kim: danışman

**K-029 · 2026-12-07 · Deponun adı: `sanattaki-intizam`**
GitHub deposu `mfatihtalu/nizam-atlasi` adından `mfatihtalu/sanattaki-intizam` adına taşındı (bilerek; danışmanın kararı). Web adresi artık https://mfatihtalu.github.io/sanattaki-intizam/ (eski `/nizam-atlasi/` adresi çalışmaz; GitHub depo bağlantılarını yönlendirir, Pages adresini yönlendirmez). Belgelerdeki adresler ve araçlardaki depo adı güncellendi; site üreticisi GitHub'da deponun güncel adını ortamdan alır. Kendi bilgisayarınızdaki kopyada: `git remote set-url origin https://github.com/mfatihtalu/sanattaki-intizam`. K-020'deki eski adres tarihî kayıt olarak bırakıldı. Projenin görünen adı da "Nizam Atlası"ndan "Sanattaki İntizam"a değişti: site, slaytlar, README ve araçların çıktıları (önceki kayıtlardaki eski ad tarihî olarak kalır).
Kim: danışman

---

**K-030 · 2026-12-07 · Slaytlar siteden kalktı; her yasa için canlı görselli bir Bilim sayfası**
Slaytlar artık sitede yayımlanmıyor (`slaytlar.html` yok; iş akışının adı `Site` oldu, `.github/workflows/site.yml`). `slayt_uret.py` yerel kullanım için kalıyor; doğrulama iş akışı her istekte yalnız slayt kaynağını üretip çalıştığını sınar. Yasa kartları katalogdan ayrıldı: `bilim/index.html` (bütün yasalar) ve her yasa kartı için `bilim/<dosya-adı>.html`. Sayfanın solunda alanlara (kartın ilk `alan` etiketi) göre açılıp kapanan, aramalı bir ağaç var; her yasaya tek tıkla gidilir. Yasa sayfasında önce canlı görsel, sonra denklem, nasıl çalışır, nerede kullanılır, sınırları, keşif, bağlantılar, kavramlar; tefekkür notu ayrı bir "mana katmanı" kutusunda (ekip notu, taslak). Canlı görseller `gorseller/canli/` altında kütüphanesiz JavaScript'tir (ortak araçlar `ortak.js`): Larmor (B₀ ile frekans, gradyanla faz ayrışması), Boltzmann (iki düzey, sıcaklıkla doluluk), manyetik rezonans (dönen çerçevede Bloch küresi, Rabi eğrisi), Bloch denklemleri (90° darbeden sonra T1/T2 sarmalı), Faraday (dönen mıknatıslanma, bobinde FID), suyun donarken genleşmesi (sıvı ↔ altıgen buz kafesi, yoğunluk). Görseller kartlardaki değerleri kullanır; abartılan ve şematik olan her şey görselin altındaki notta yazılıdır. Katalog, harita ve adaylar sayfaları yasa kartları için bu sayfalara bağlanır.
Gerekçe: Danışmanın kararı: eski slayt sayfası kalkmalı; bilimsel hakikat hareketli görsellerle hızlıca anlaşılmalı ve her yasaya ağaçtan hemen erişilmeli.
Kim: danışman

**K-031 · 2026-12-07 · Bölüm adları: Manevi ve Maddi**
Sitenin iki ana bölümünün adı değişti: "Katalog" artık **Manevi** (`manevi.html`: ayet, mucize, Risale kartları), "Bilim" artık **Maddi** (`maddi/index.html` ve her yasa için `maddi/<dosya-adı>.html`). Menü, ana sayfa, sayfa başlıkları ve adresler buna göre güncellendi; eski adresler (`katalog.html`, `bilim/`) artık üretilmiyor. Kart türlerinin adları (Kur'an, Mucizeler, Risale-i Nur, Bilim) ve haritadaki tür adları değişmedi.
Gerekçe: Danışmanın kararı.
Kim: danışman

**K-032 · 2026-12-08 · Risale kartında veçheler (`vecheler`)**
Risale şemasına isteğe bağlı `vecheler` listesi eklendi. Her öğe: `id` (kart içinde tekil kısa kimlik), `ad` (metnin kendi kelimesiyle kısa ad), `metin` (orijinal ifadeden birebir parça), isteğe bağlı `metin_id`. Doğrulayıcı her parçanın orijinal ifadede birebir ve metindeki sırayla geçtiğini, kimliklerin tekil olduğunu denetler. Sitede veçheler orijinal ifadenin içinde numaralı ve işaretli gösterilir (her birinin kendi çapası var: `manevi.html#<kart>--<veçhe>`); slaytlarda konuşmacı notundadır. İlk uygulama: `risale.tohumlardaki-intizam` (Şualar, Onbeşinci Şuâ: nutfe, yumurta, tohum ve çekirdeklerin "on beş dil"i; cümlenin tamamı `orijinal_ifade`'de, on beş veçhe ayrı öğe). Veçhelere bölüş ekip okumasıdır; metin numaralamıyorsa doğrulama notu düşülür.
Gerekçe: Danışmanın uyarısı: Risale'deki geniş bir hakikati tek cümlelik özetle karta aktarmak onu daraltıyor; her veçhe ayrı öğe olarak durmalı ki ileride ayrı ayrı bilim kartlarına bağlanabilsin.
Kim: danışman

**K-033 · 2026-12-08 · 19. Mektup'tan mucize kartları; `risale_metni` ve `ravi`**
Mu'cizât-ı Ahmediye'deki (Ondokuzuncu Mektup) mucizeler, her Misal/Hâdise bir kart olacak şekilde Mucizeler bölümüne aktarılır; İşâret İşâret ilerlenir, pilot Dokuzuncu İşâret'tir (ağaçların emre itaati, 8 kart). Mucize şemasına isteğe bağlı `risale_metni` listesi eklendi: Risale'nin mucizeyi anlatan cümleleri birebir (`metin` + `metin_id`); misalin tamamı `risale_yeri.metin_id`'dedir. Depo herkese açık ve Risale alıntıları kısa kalmalı olduğundan misalin tamamı değil, mucizeyi anlatan cümleler taşınır; Arapça hadis lafzı içeren cümleler alınmaz (K-024) ve doğrulama notunda yeri gösterilir. `rivayetler` öğelerine `ravi` (Risale'nin andığı râvi) eklendi; eser Risale'nin andığı, yer yayıncının dipnotundaki gösterimdir ("yayıncı dipnotu, e-Risale"); sıhhat `belirlenmedi`, sunnah.com kimliği doğrulanmadan yazılmaz. Teknoloji ufku her kartta ekip önerisidir (`ekip_yorumu`). Sitede mucize kartında Risale metni, rivayetler ve tevatür gösterilir; slaytlarda Risale metni konuşmacı notundadır.
Gerekçe: Danışmanın kararı: hadislerle anlatılan mucizeler kart olarak aktarılsın; her misal ayrı kart, önce bir İşâret'le biçim görülsün; teknoloji ufku için ekip önerisi; Risale metninden mucizeyi anlatan cümleler.
Kim: danışman

**K-034 · 2026-12-08 · Mucize kartı sadeleşti: rivayet, tevatür ve Risale metni yok**
Danışman kartlara bakıp şöyle karar verdi: başlık ve tek cümlelik öz uygun; 19. Mektup'taki orijinal ifadenin karta taşınması özü tekrar ediyor, gerek yok, yalnız yeri özün sonunda gösterilsin; teknoloji ufku uygun; rivayetler ve tevatür bilgisine gerek yok, çünkü Risale-i Nur güvenilir bir kaynaktır. Buna göre: K-033'te eklenen `risale_metni` alanı şemadan kaldırıldı; `tevatur` artık zorunlu değil; Risale-i Nur'a dayanan mucizede `rivayetler` ve `tevatur` yazılmaz (alanlar şemada isteğe bağlı kalır); 19. Mektup kartları için rivayet uyarısı kalktı. Sitede mucize kartında başlık, öz (sonunda Risale'deki yeri) ve teknoloji ufku gösterilir; slaytlarda rivayet tablosu ve tevatür yok. Dokuzuncu İşâret'in sekiz kartı buna göre sadeleştirildi.
Gerekçe: Danışmanın kararı (yukarıda).
Kim: danışman

**K-035 · 2026-12-08 · Risale taraması: kudret sırları kartları**
Kudretin büyük-küçük eşitliğini anlatan sırlar Risale-i Nur eklentisiyle tarandı: Yirmidokuzuncu Söz › İkinci Maksad › Üçüncü Esâs (ve Netice'si), Onuncu Söz Hâtimesi, Yirminci Mektup › Onuncu Kelime ve Nokta › Haşir › Üçüncü Nokta okundu. Eserler sırları farklı sayıyor: Nokta ve Yirmidokuzuncu Söz "şeffâfiyet, mukàbele, muvâzene, intizam, tecerrüd, itâat"; Onuncu Söz Hâtimesi "nurâniyet, şeffâfiyet, intizam, imtisal, muvâzene"; Yirminci Mektup "nurâniyet, şeffâfiyet, mukàbele, muvâzene, intizam, itâat". Bu yüzden yedi sırrın her birine kart açıldı (itaat kartı vardı), bir de çatı kartı: `risale.kudrete-nisbeten-musavat` (Üçüncü Esâs'ın üç mes'elesi: kudret zâtiyedir, melekûtiyete taalluk eder, nisbeti kanunîdir; her biri bir veçhe). Kartlarda orijinal ifade ve temsil birebirdir; temsil mümkünse ikinci bir eserdeki anlatımdan (ör. Onuncu Söz Hâtimesi) alındı; hakikat ekip özeti yerine metnin kendi cümlesidir (Üçüncü Esâs'ın Netice ve Hülâsası veya Onuncu Söz Hâtimesi c019); bu cümlelerin sırlara karşılık gelişi ekip okuması olarak not edildi. Veçheler (K-032): şeffâfiyet ve mukàbelede "müzâhemetsiz, tecezzîsiz, tenâkussuz" (mukàbelede ayrıca "nisbeti bir"), muvâzenede güneşten zerreye ölçek, tecerrüdde beş yön, itaatte "nokta-i kemâl → meyil → ihtiyaç → iştiyak → incizab" zinciri. Sitede orijinal ifadenin dışındaki cümlelerden gelen veçheler kendi metinleriyle numaralı liste olarak gösterilir.
Gerekçe: Danışmanın isteği: Risale-i Nur taraması yapılıp kartları eklensin, veçheler ihmal edilmesin.
Kim: danışman

**K-036 · 2026-12-08 · Fiziğin temel yasaları ve sade canlı görseller**
Bilim (Maddi) bölümü fiziğin temel yasalarıyla genişletildi: Newton'un üç yasası, evrensel kütle çekimi, enerjinin korunumu (termodinamiğin birinci yasası), termodinamiğin ikinci yasası, Coulomb, Ohm, Snell, Hooke, Arşimet ve Kepler yasaları (12 kart). Kartları danışman açtı (`sorumlu: danisman`); öğrenci gözden geçirecek (K-011); açmadan önce öğrencinin aynı yasalar üzerinde açık bir çalışması olmadığı denetlendi. Kaynaklar orijinal eserlerdir (Newton 1687, Kepler 1609/1619, Coulomb 1785, Ohm 1827, Helmholtz 1847, Clausius 1865 …) ve genel başvuru olarak Feynman Lectures; kaynakçaya cilt/sayfasız eklendi, doğrulama notu düşüldü. Sayısal değerler CODATA'dandır (G, k). Her yasaya sade bir canlı görsel yazıldı: tek hareketli sahne, tek cümlelik başlık, en fazla bir kaydırıcı ve tek satırlık okuma; şematik olan her şey görselin altındaki notta. İki yasa-yasa bağlantısı eklendi (`turetilir`, ekip yorumu): Kepler ← kütle çekimi, Coulomb ← Maxwell. Kalıp etiketleri keşif katmanında yeni `ayni_kalip` adayları doğurur (ör. kütle çekimi ~ Coulomb: ters kare).
Gerekçe: Danışmanın isteği: önce bilim kartları genişletilsin, temel yasalar basit ve anlaşılır görsellerle anlatılsın; görseller sade, tek bakışta; hepsi bir seferde yayımlansın.
Kim: danışman

**K-037 · 2026-12-08 · Sistem incelemesi ve ilk iyileştirmeler**
Sistemin bütünü incelendi; bulgular, öneriler ve karar bekleyen konular `notlar/sistem-incelemesi.md` dosyasında. Hemen yapılanlar: (1) Kanıtı ancak ekip yorumuna dayanak olabilen keşif yöntemleri (ortak kavram, metin benzerliği) yalnız metinle ya da tefsirle kurulabilen türleri (`anlatir`, `tefsir_eder`, `temsil_olarak_kullanir`) artık önermiyor; aday tablosu bir türün ekip yorumuyla kurulup kurulamayacağını `kuran_izinli`yi de okuyarak gösteriyor (`ekip_yorumu_olur`). Bu, "canlılar" kavramından doğan 16 anlamsız ayet → mucize adayını kaldırdı. (2) `dogrula.py` görseli olmayan yasa kartını ve kartı olmayan görseli uyarıyor (K-030'un denetimi); GitHub görsellerin JavaScript sözdizimini her istekte sınıyor. (3) Maxwell denklemlerinin canlı görseli yazıldı. (4) Sitede **Durum** sayfası (`durum.html`): kart ve bağlantı sayıları, tekrar eden doğrulama işleri, hakem bekleyen bağlantılar, eksikler; kart sayıları için tek kaynak. (5) Mobil düzeltmeler: Manevi'de taşma; Maddi'de dar ekranda önce içerik; canlı görsellerde tuvale sığmayan yazı küçülür.
Gerekçe: Danışmanın isteği: sistemin tasarımsal ve organizasyonel eksikleri çıkarılsın, rapora dayanarak iyileştirmeler başlatılsın. Karar gerektiren öneriler (şema, süreç, iş bölümü) ayrıca soruldu.
Kim: danışman (Claude ile)

**K-038 · 2026-12-08 · Mucize kartları temaya göre gruplanır; çeşitler veçhe olur**
19. Mektup'taki mucizeler artık her misal ayrı kart olarak değil, temasına göre tek kartta toplanır (K-033'ün "her Misal bir kart" kuralının yerine). Kartın `vecheler` alanı mucizenin çeşitlerini taşır: her veçhede kısa ad, tek cümlelik öz, Risale'deki yerler (`yerler`: bölüm ve cümle kimliği) ve isteğe bağlı kendi teknoloji ufku. Bir misal birden çok veçheye girebilir. İlk uygulama: Dokuzuncu İşâret'in sekiz kartı `mucize.agac-mucizeleri` kartında dört veçhede toplandı (yerinden çıkıp gelmesi, konuşması, birleşip perde ve duvar olması, yol vermesi); eski sekiz kart silindi, ufukları ilgili veçhelere taşındı. Şemaya `vecheler` eklendi (`sema/mucize.schema.json`), şablon, doğrulayıcı, site ve slayt buna göre güncellendi. Aynı gün ana sayfanın çerçeve kutularında "Risale kanunu" adı "Risale" oldu ve "Bilimsel yasa" kutusu en sona alındı.
Gerekçe: Danışmanın isteği: ağaçla ilgili hadisler tek kartta toplansın, ağacın yerinden çıkıp yürümesi, konuşması gibi veçhelere ayrılsın.
Kim: danışman

**K-039 · 2026-12-08 · Mu'cizât-ı Ahmediye'nin tamamı tema kartlarına aktarıldı**
Ağaç kartında "yerinden çıkıp gelmesi", "birleşip perde ve duvar olması" ve "yol vermesi" tek veçhede ("Emre uyup hareket etmesi") birleşti; Onuncu İşâret'in kuru direği (hanîn-i cizi') metnin kendisi onu ağaç mucizesine bağladığı için ("o da ağaçtır; cinsi birdir") aynı karta üçüncü veçhe oldu. Mucize anlatan öteki İşâretler on yeni kartta: bereket (Yedinci Nükteli), su (Sekizinci), taş ve dağ (Onbirinci ve Onikinci), şifa (Onüçüncü), duâ (Ondördüncü), hayvanlar; ölüler, cinler ve melekler; korunma (Onbeşinci'nin üç şûbesi), gaybî haberler (Dördüncü–Altıncı Nükteli), irhâsât (Onaltıncı). Kart dışı kalanlar: Birinci–Üçüncü Nükteli (giriş ve mucizelerin türleri), Dördüncü Nükteli'nin esasları (gaybî haberlerin usulü), Yedinci'nin "Nükte-i Mühimme"si, Onyedinci (Zât'ın kendisi; danışman kararıyla kart yapılmadı), Onsekizinci (Kur'an; Yirmibeşinci Söz'e havale ediyor), Ondokuzuncu Nükteli (risaletin hülâsa delili). Öz, veçhe özü ve ufuk açıklaması tek kısa cümle; yerler sitede ve slaytta kısaltılır ("Misâl 1–3, 5"). Ölüler/cinler/melekler ile irhâsât kartlarının ufku zayıf, doğrulama notu düşüldü.
Gerekçe: Danışmanın isteği: üç veçheyi birleştir, izahı uzatma, çok özlü yap; Mu'cizât-ı Ahmediye'deki diğer mucizeleri de bu minvalde kartlara dönüştür.
Kim: danışman

**K-040 · 2026-12-08 · Önce kartlar, sonra bağlantılar; bütün bağlantılar kaldırıldı**
Çalışma iki faza ayrıldı: Faz 1'de Maddi ve Manevi kartların inşası tamamlanır, Faz 2'de düğümler arasındaki bağlantılar kurulur. O güne kadar kurulmuş 23 bağlantı (yasalar.yaml'da 2 `turetilir`, pilot-mr.yaml'da 3, kopruler.yaml'da 16) silindi; dosyalar başlık yorumlarıyla boş duruyor, eski içerik `37de226` commit'inde. Doğrulayıcı yalnız yorumdan oluşan bağlantı dosyasını boş liste sayıyor; Durum sayfası bağlantı yokken aşamanın açılmadığını söylüyor. Bağlantı önerileri (`notlar/baglanti-onerileri.md`, A–D) ve keşif adayları Faz 2 için bekliyor; `kapsar` türü kararı da Faz 2'ye kaldı. Bağlantı için açılan kartlar (üç ayet, beş Risale) yerinde.
Gerekçe: Danışmanın kararı: Maddi ve Manevi kartlar henüz yeterli düzeyde inşa olmadı; ilişkiler kısmına kartlar tamamlanınca geçilecek.
Kim: danışman

**K-041 · 2026-12-08 · Hakemler**
Bilim alanının hakemi öğrenci; ilahiyat, Risale ve bilim alanlarının hakemi danışman. Kart onayları ve Faz 2'deki bağlantı onayları (K-006) bunlardan gelir.
Gerekçe: Sistem incelemesinin (K-037) yedinci karar bekleyen konusu.
Kim: danışman

**K-042 · 2026-12-08 · Tefsir eserleri: Risale-i Nur ve Râzî**
Ayet kartındaki "en az iki tefsir" için temel tefsir Risale-i Nur'dur (eklentide `find_ayah`, bağlamında okuma, `cite`; Risale ayete değinmiyorsa not bunu söyler), ikincisi Fahreddin er-Râzî, Mefâtîhu'l-gayb (quran.ai `ar-alrazi`). 31 ayet kartındaki boş tefsir yer tutucuları (Taberî, Râzî, Elmalılı) bu ikisiyle değişti; şablon da öyle. Risale notunda cümle kimliğini taşıyacak alan notlar yazılmaya başlarken konuşulacak (şema).
Gerekçe: Danışmanın kararı; projenin çerçevesi (K-008) Risale-i Nur'u Kur'an'ın kâinatla ilişkisini açan tefsir olarak alıyor.
Kim: danışman

**K-043 · 2026-12-08 · Risale'de yer bilgisi: e-Risale cümle kimliği yeter**
Risale ve mucize kartlarında yer bilgisi e-Risale cümle kimliğidir (`metin_id`); basılı sayfa ve baskı istenmez. Doğrulayıcı onay için baskı yerine cümle kimliği arıyor; kartlardaki "sayfa numarası basılı bir baskıyla eşleştirilecek" notları (25 kart) kapandı. `sayfa` alanı isteğe bağlı kaldı.
Gerekçe: Sistem incelemesinin (K-037) dördüncü karar bekleyen konusu; cümle kimliği değişmez ve yeniden doğrulanabilir (K-016).
Kim: danışman

**K-044 · 2026-12-08 · Tefsir yalnız Risale-i Nur**
Ayet kartlarında tefsir yalnız Risale-i Nur'dur; K-042'deki Râzî kaldırıldı. Kart incelemeye gitmeden en az bir Risale tefsir notu dolu olmalı (doğrulayıcı); not, Risale'nin ayeti anlattığı yerin kısa ve sadık özeti ve o yerin cümle kimliğidir (`tefsir_notlari[].metin_id`, ayet şemasına eklendi). Ayeti birkaç yerde anlatıyorsa her yer ayrı not olur; değinmiyorsa not bunu söyler. 31 ayet kartının yer tutucuları ve "tefsirlerle karşılaştırılacak" doğrulama notları buna göre değişti.
Gerekçe: Danışmanın kararı: Külliyat zaten çok geniş; onu başka tefsirlerle daha da genişletmeye gerek yok.
Kim: danışman

**K-045 · 2026-12-08 · Risale merkezli tarama; kart birimi hakikattir**
Manevi kanat Risale-i Nur merkezli kurulur: Külliyat Sözler'in Birinci Söz'ünden başlayarak sırayla okunur, hakikatler, sırlar, düsturlar ve kanunlar özlü kartlarda toplanır; Risale'nin açıkladığı ayet ve hadisler de kart olur. Bilim kanadını öğrenci her gün genişletir. Kart birimi metin bölümü değil hakikattir: aynı hakikati anlatan yerler tek kartta toplanır, kart sayısını çoğaltmak amaç değildir. Risale şemasına eklenenler: `yerler` (aynı hakikatin öteki yerleri), `kuran_atiflari` (metnin andığı ayetler, cümle kimliğiyle), `olgular` (metinde geçen fiziksel olgular; Durum sayfasında bilim kanadına liste, bağlantı değildir), `iman_hakikati` kategorisi; `yer.sayfa` ve `yer.baski` artık zorunlu değil (K-043). Ayet kartı ölçütü: Risale ayeti açıklıyor ya da bir hakikate dayanak yapıyorsa kart; geçerken anılan ayet yalnız atıfta kalır. Tarama kaydı `notlar/risale-taramasi.md`. İlk bölüm Birinci Söz: `risale.besmele-sirlari` (yedi veçhe), ayet kartları Fâtiha 1, Fâtiha 5, Rûm 22, `hadis.rahman-suretinde-insan`; Üçüncü Sır'daki dört yüz bin tâife yeri mevcut `risale.dort-yuz-bin-taife` kartına eklendi.
Gerekçe: Danışmanın planı ve onayı: geniş Külliyattaki hakikatleri özlü kartlarda toplamak, aynı toplamayı bilim tarafında da yapıp iki düğüm bulutunu bir sonraki adımda birleştirmek; maddi keşiflerle manevi hakikatlerin ışığını birlikte kullanarak özgün çalışmalar üretmek.
Kim: danışman

**K-046 · 2026-12-08 · Hadis kart türü**
Yeni kart türü `hadis` (`sema/hadis.schema.json`, `sablonlar/yeni-hadis.yaml`, `kartlar/hadis/`): Risale'nin açıkladığı hadis. Kartta kısa ad, tek cümlelik öz (Risale'nin açıklaması), Risale'deki yeri, e-Risale dipnotundaki kaynak gösterimi ve varsa sunnah.com kimliği bulunur; hadis metni yazılmaz, sıhhat hükmü verilmez (K-024). Site (Manevi'de "Hadisler" bölümü, ana sayfada düğme), slaytlar, keşif ve veritabanı yeni türü tanıyor. Slaytlarda mucize bölümünün başlığı "Hadisler"den "Mucizeler"e döndü; "Hadisler" artık hadis kartlarının bölümüdür.
Gerekçe: Danışmanın onayladığı plan: Risale'de ele alınan ayetler ve hadisler kartlara dönüştürülecek.
Kim: danışman

**K-047 · 2026-12-08 · Ayrı mucize türü kalktı: rivayetler Hadisler'de, Kur'an'dakiler "Mucizeler" kartında**
Mucize kart türü kaldırıldı (şema, şablon, doğrulayıcı, site, slaytlar, keşif, veritabanı). Ondokuzuncu Mektûb'un on bir tema kartı `kartlar/hadis/` altına taşındı (`hadis.agaclar`, `hadis.su`...; adlar kısa konu adı oldu); hadis şemasına `vecheler` ve `kuran_atiflari` eklendi. Kur'an'ın andığı peygamber mucizeleri Ayetler altında tek bir derleme kartında toplanır: `ayet.mucizeler` ("Mucizeler"); her veçhe kendi ayetleri (`ayet_yerleri`) ve Risale tefsir notuyla. Ayet şeması derleme kartına izin veriyor (kendi `sure`/`ayetler`/`yapi` alanı olmaz). İlk veçhe Hz. Süleyman'ın rüzgârla yolculuğu (Sebe 12; Yirminci Söz'ün İkinci Makamı); Enbiyâ 81 Risale'de geçmediği için alınmadı. Teknoloji ufku alanı kaldırıldı; `ufuk_gosterir` bağlantı türü de kalktı, `anlatir` artık ayet → hadis, `adeti_asar` hadis ya da ayet → yasa. Slaytlardan mucize bölümü ve ufuk bandı çıktı; slayt sistemi duruyor. "Mucize" kelimesi etkin dosyalardan çıkarıldı; yalnız "Mucizeler" kartının kendisi, Risale'nin kendi başlıkları (Mu'cizât-ı Ahmediye) ve bu günlüğün eski kayıtları kaldı.
Gerekçe: Danışmanın kararı: 19. Mektup'taki rivayetlerin tamamı hadis olduğu için Hadis başlığında toplanmalı; Kur'an'da anılan mucizeler ayet olarak Ayetler altında bir kartta durmalı.
Kim: danışman

**K-048 · 2026-12-08 · Kart ölçütü: maddi dayanak**
Manevi kanatta yalnız maddi dayanağı olan bilgi kart olur: ayet, hadis ve Risale metinlerinin vurguladığı fiziksel olgular, müşahhas örnekler ve maddi temsillerin dayandığı hakikatler. Maddi bir dayanağı olmayan manevi ayet, hadis ya da Risale bilgisi kart yapılmaz; taramada geçtiği yer yalnız tarama kaydına yazılır. Buna göre silinenler: ayet kartları Fâtiha 5, Bakara 3, Bakara 21, Nahl 128; Risale kartları `imandaki-saadet`, `ibadetin-saadeti`, `namaz-bileti`; hadis kartları `rahman-suretinde-insan`, `namaz-dinin-diregi` (silinen ayetlerin önbellekteki Arapça metni ve meali de çıkarıldı). Kalan: `risale.iki-vazife` (canlıların beslenmesi ve rızık olguları). Manevi'deki "Diğer" ayet grubunun adı "RisoNur" oldu: Risale'de tefsir edilen ayetler. Fâtiha 1 (Besmele) ayet kartı onaylandı.
Gerekçe: Danışmanın kararı: amaç, ayet, hadis ve Risalelerde vurgu yapılan fiziksel olguları, müşahhas örnekleri ve maddi temsillerin dayandığı hakikatleri düğümlerde toplamak.
Kim: danışman

**K-049 · 2026-12-08 · Olgu: hakikat ile yasa arasında köprü düğümü**
Kur'an, hadis ve Risale-i Nur'da yer alan maddi olgular, dayandıkları manevi hakikatlerle bilimsel yasalar arasında köprüdür. Olgu ayrı bir düğümdür: `olgular/olgular.yaml` sözlüğünde bir kez tanımlanır (kimlik, iki dilli ad, tek cümlelik tarafsız tanım, bilim kanadının alanları, durum; şema `sema/olgu.schema.json`). Ayet, hadis ve Risale kartları `olgular` alanıyla olguya atıf yapar: ayette Arapça kelimeler (`arapca`, vurgu biçiminde), Risale ve hadiste cümle kimliği (`metin_id`); hadis tema kartında ve derleme ayet kartında atıf veçhede de durabilir. Hadislerdeki hârika hâdiselerde olgu, hâdisenin aştığı olağan işleyiştir (ör. su kaynaktan akar). Risale kartlarındaki eski serbest olgu listesi (K-045) sözlüğe taşındı. Mevcut ayet, hadis ve Risale kartları dolduruldu: 51 olgu, 53 kart. Olgu atfı olmayan kartlar: ayet Kalem 1-2, Lokmân 28, Mürselât 1-7, Nâziât 1-5, Sâffât 1-4; hadis Gaybî haberler, Ölüler-cinler-melekler; Risale İtaat sırrı. Sitede yeni **Olgular** sayfası (her olgu, onu anan kartlar, Faz 2'de yasası), kartlarda "Olgular" satırı, ilişki haritasında olgu düğümleri; veritabanında `olgu` düğümleri ve `dugum_olgu` tablosu. Faz 2'de olgudan yasaya bağ kurulur (tür adı o zaman kararlaştırılacak). Olgu adları, tanımları ve eşlemeler ekip okumasıdır (durum taslak).
Gerekçe: Danışmanın kararı: maddi olgular, dayandıkları manevi hakikatlerle bilimsel maddi yasalar arasında bir köprü olacak.
Kim: danışman

**K-050 · 2026-12-08 · Maddi olgusu olmayan kartlar silindi; İtaat sırrı kaldı**
K-048 ve K-049'a göre olgu atfı olmayan kartlar silindi: ayet Kalem 1-2, Lokmân 28, Mürselât 1-7, Nâziât 1-5, Sâffât 1-4 (önbellekteki Arapça metin ve meal de çıkarıldı); hadis Gaybî haberler, Ölüler-cinler-melekler. İtaat sırrı danışmanın kararıyla kaldı: Risale bu sırrın kuvvetini, donarken demiri parçalayan suyla gösterir (Yirmidokuzuncu Söz, Altıncı Temsîl); bu olgu sözlüğe eklendi (`suyun-donarken-genlesmesi`) ve karta bağlandı. Artık her ayet, hadis ve Risale kartının en az bir olgusu var (52 olgu, 54 kart). Bilim kanadındaki `yasa.suyun-donarken-genlesmesi` kartı Faz 2'de bu olgunun yasa ucudur.
Gerekçe: Danışmanın kararı: maddi dayanağı olmayan kart tutulmaz; İtaat sırrı önemli.
Kim: danışman

**K-051 · 2026-12-08 · Kart az, olgu zengin: özellik, rol ve kartsız olgu yerleri**
Faz 2'de olgudan yasaya bağ, olgunun adıyla değil, metnin olguda vurguladığı özellikle kurulur. Bu yüzden: (1) her olgu atfına isteğe bağlı `ozellik` (metnin olguda vurguladığı özellik, kısa, ekip sözüyle) ve `rol` alanı eklendi; `rol: dayanak` hakikatin olgunun işleyişine dayandığını (ör. donan suyun demiri parçalaması, Güneş'in her damlada görünmesi), `rol: ornek` olgunun benzetme ya da örnek olarak geçtiğini söyler. (2) Risale kartı yalnız dayanak olgusu olan hakikate açılır; bütün olguları örnek olan Risale kartı doğrulayıcıda uyarıdır. (3) Olgunun yalnız örnek olarak geçtiği Risale yeri kart yerine olgu sözlüğünde olgunun `yerler` listesine yazılır (bölüm, cümle kimliği, özellik); böylece olgu düğümü Külliyat'ta geçtiği yerleri toplar, kart sayısı şişmez. Şema: `ortak.schema.json` (`olgu_ozelligi`, `olgu_rolu`), `olgu.schema.json` (`yerler`); veritabanında `dugum_olgu`'ya `ozellik` ve `rol` sütunları, yeni `olgu_yer` tablosu; Olgular sayfası her yerin özelliğini ve rolünü, Durum sayfası özelliği ve rolü yazılmamış atıf sayısını gösterir. Buna göre Altıncı Söz'ün `risale.emanetin-satisi` kartı kaldırıldı (göz, tat alma, tohum ve dünyanın değişmesi örnek düzeyinde), dört yeri olgu sözlüğüne taşındı; Yedinci Söz kart açmadan dört olgu yeriyle işlendi (yeni olgular: `goruntunun-yenilenmesi`, `istah`). Mevcut kartların atıflarına özellik ve rol henüz yazılmadı.
Gerekçe: Danışmanın kararı: manevi tarafta birikenlerin ileride maddi yasalarla münasebetleri aranacak; bağın taşıyıcısı olgunun vurgulanan özelliğidir.
Kim: danışman

**K-052 · 2026-12-08 · Ana sayfada Çizge ve keşif kaldırıldı**
Ana sayfadaki "Çizge ve keşif" kutuları (Kavramlar, Bağlantılar, Keşif adayı ve Tanzil sayısı) Faz 1 boyunca kaldırıldı; İlişki haritası, Durum ve Veritabanı sayfaları duruyor, kavram sözlüğü ve keşif araçları değişmedi.
Gerekçe: Danışmanın kararı: şu anda manevi kısmın inşasına odaklanılıyor; bağlantı ve keşif Faz 2'nin işi.
Kim: danışman

**K-053 · 2026-12-08 · Esmâ temel katman: her olgu bir isme dayanır**
Kâinattaki her olgu bir isme dayanır; Risale bunu açıkça söyler: herbir şeyin hakikati bir isme ya da çok isme dayanır (Otuzikinci Söz, Üçüncü Mevkıf). Esmâ projenin en temel katmanıdır: **Esmâ → olgu**, sonra **manevi hakikat ← olgu → bilimsel yasa**. (1) Yeni isim sözlüğü `esmalar/esmalar.yaml` (şema `sema/esma.schema.json`): kimlik, iki dilli ad, durum; Risale'nin bir fenni o isme dayandırdığı yerler `fen` alanında (Hakîm → hikmet, Şâfî → tıp, Mukaddir ve Adl → hendese; Yirminci Söz'ün İkinci Makamı, Otuzikinci Söz). (2) Her olgu atfına ve her kartsız yere metnin **o bağlamda kendisinin andığı** isim yazılır: `esma: [{isimler: [...], ifade, metin_id}]` (Risale ve hadis; ifade metinden birebir) ya da `{isimler, meal, arapca}` (ayet; meal sözü kartın Diyanet mealinde, kelimeler kartın ayet aralığında); bağlam önce cümle, sonra paragraf, sonra bölümdür (ör. Yirmidokuzuncu Söz Üçüncü Esâs'taki "bir Kadîr ki" o esâsın temsillerini kuşatır). İsim türevle anılıyorsa (Rahmâniye, Ehadiyet, Rubûbiyet, İlâhî) kökü yazılır; Zülcelâl → Celîl, Zülcemâl → Cemîl; isimlere bölüş ekip okumasıdır. (3) Metin o bağlamda bir isim anmıyorsa isim tahminle yazılmaz: `esma_notu: isim bağlamda anılmıyor`. Özellikler de bağlamdan yeniden okundu ve dayandığı ismi yansıtacak biçimde yazıldı; her atfa `rol` yazıldı (106 kart atfı: 58'inde isim, 48'inde not; 8 kartsız yerin hepsinde isim). Bütün Risale ifadeleri eklentinin `cite` aracıyla doğrulandı. Veritabanında `esma.<kimlik>` düğümleri, `esma_atif` (isim, olgu, kart ya da yer, ifade, kaynak) ve `esma_fen` tabloları; sitede yeni **Esmâ** sayfası (her isim, Risale'nin ona dayandırdığı fen ve ona dayanan olgular), ana sayfada köprünün üstünde "Esmâ · temel" kutusu, Olgular sayfasında her yerin yanında ismi, ilişki haritasında isim düğümleri (yıldız) ve isim → olgu kenarları; Durum sayfası Esmâ'sı işlenmemiş atıfları sayar.
Gerekçe: Danışmanın kararı: kâinattaki her olgu, her görünen hakikat temelde bir Esmâ'ül-Hüsnâ'ya dayanır; en doğru ve sarsılmaz hakikatler Esmâ'dır; bağlamı gözetmeyen olgu çıkarımı sağlıklı değildir.
Kim: danışman

**K-054 · 2026-12-08 · Esmâ Cevşenü'l-Kebîr'den öğrenilir**
İsim katmanının kaynağı Cevşenü'l-Kebîr'dir. Risale bu münâcâtı binbir isimle Hâlık'ı emsalsiz bir tarzda tavsif ve tarif eden dua olarak anar (Şuâlar, Onbeşinci Şuâ) ve müellifin onu kendine üstad edip her gün okuduğunu söyler (Sikke-i Tasdîk-i Gaybî). Cevşen eklentide var (Hizbü Envâri'l-Hakāik › Cevşenü'l-Kebîr; metin risaleoku.com); 100 babın tamamı okundu. (1) İsim sözlüğündeki her isim Cevşen'deki yerine dayanır: `cevsen: {bab, metin_id, ifade}`; ifade ismin geçtiği yerdir, Cevşen ismi yalnız fiille anıyorsa o fiilin geçtiği yer (Mürsil: rüzgârları gönderen; Müsahhir: Güneş'i ve Ay'ı musahhar kılan). Yalın geçmeyen isimler `not`ta söylenir (Hak: "yâ Ehakk"; Adl: "Âdil"). Kadîr'in yeri "yâ Kadîr" (68. bab). (2) Cevşen bir olguyu ya da öznesini kendi kelimesiyle anıyorsa bu ifade olgu sözlüğünde olgunun `cevsen` listesine yazılır: `{isimler, bab, metin_id, ifade}` (ör. tohumun filizlenmesi: "yâ Fâlika'l-habb", 20. bab; yer, dağlar, Güneş, Ay: "yâ men ceale…", 67. bab; gece-gündüz: "yâ men yukallibu'l-leyle ve'n-nehâr", 61. bab). İfade fiil kalıbındaysa isim o fiilin ism-i fâilidir (ceale → Câil); eşleme ekip okumasıdır. 32 olguya 40 ifade yazıldı; Cevşen'de olgunun kendi kelimesi geçmeyen olgulara ifade yazılmadı (tahmin edilmedi). 17 yeni isim sözlüğe eklendi (Bedî', Râfi', Câil, Mukallib, Münşi', Münzil, Fâlik, Musavvir, Mülevvin, Mükevvir, Muhavvil, Hayy, Hamîd, Münevvir, Mürsil, Müsahhir, Muhyî); sözlükte 43 isim, hepsinin Cevşen yeri var. Bağlam katmanı (K-053) değişmedi: metnin o yerde andığı isim yine atıfta durur; "isim bağlamda anılmıyor" notu da kalır, olgunun ismi artık Cevşen satırından görünür. Bütün Arapça ifadeler eklentiden birebir alındı ve `cite` ile doğrulandı. Doğrulayıcı bab numarasını cümle kimliğinden hesaplayıp denetler (`ortak.cevsen_babi`); veritabanında `esma_cevsen` tablosu; Esmâ sayfasında her ismin Cevşen yeri ve Cevşen'de birlikte anıldığı olgular, Olgular sayfasında her olgunun Cevşen satırı, haritada bu kenarlar; Durum sayfası hiçbir katmanda ismi yazılmamış olguları sayar (5: tatlı ve acı su, kuru toprağın suyla canlanması, gemilerin yüzmesi, süt, deve).
Gerekçe: Danışmanın sözü: Esmâ'ül-Hüsnâ en iyi Cevşenü'l-Kebîr'den öğrenilir.
Kim: danışman

**K-055 · 2026-12-08 · Cevşen eşlemesinin ölçütü: olguda görünen iş**
K-054'te Cevşen ifadesi yalnız olgunun kelimesi Cevşen'de geçiyorsa yazılmıştı; bu ölçüt dardı: bahardaki canlanma Muhyî'ye bağlanmış, kuru toprağın suyla canlanması bağlanmamıştı. Ölçüt: Cevşen olguyu **ya da olguda görünen işi (fiili)** anıyorsa o ifade ve çağırdığı isim yazılır (canlanma → ihyâ → Muhyî, Hayy). Bu ölçütle yedi olguya dokuz ifade eklendi: kuru toprağın suyla canlanması (90. babda yan yana: yağmuru yalnız O indirir, ölüyü yalnız O diriltir → Münzil, Muhyî; 69. bab: ölüleri dirilten Hayy), donarken genleşen su (her şey kudretine teslim → Kadîr), Yerküre'nin hareketi (yeri karargâh kılan → Câil), hayvan davranışı (takdir edip yol gösteren → Mukaddir, Hâdî), annelerin şefkati (şefkatlisi olmayanın Şefîk'i), güneşin aksi ve aynalarda aks (nuru nurlandıran → Münevvir). İki yeni isim: Hâdî, Şefîk (sözlükte 45 isim). Hiçbir katmanda ismi yazılmamış 4 olgu kaldı (tatlı ve acı su, gemilerin yüzmesi, süt, deve). Danışman K-054'ün gözden geçirilecek okumalarını uygun buldu: fiil kalıbında ism-i fâil (Câil, Mürsil, Müsahhir), Hak → "yâ Ehakk", Adl → "Âdil", ses → Hamîd, terazi ve denge → "her şeye bir kadr kılan", renk olguları → Mülevvin, Cevşen metninin kaynağı risaleoku.com.
Gerekçe: Danışmanın düzeltmesi: kuru toprağın suyla canlanması Muhyî ve Hayy isimlerine dayanır; eşleme kelimeye değil olgudaki işe bakmalı.
Kim: danışman

**K-056 · 2026-12-08 · İsmi kalmamış dört olgunun ismi**
Hiçbir katmanda ismi yazılmamış dört olgunun ismini danışman okudu: devenin yaratılması → Hâlık; süt → Rezzâk; gemilerin yüzmesi → Kadîr (her şeye gücü yeten); tatlı ve tuzlu su → Hâlık. Her biri olgu sözlüğünde, Cevşen'in o ismi "her şey" üzerinden andığı ifadeyle yazıldı: "yâ men hüve hâlıku külli şey'" (16. bab), "yâ râzıka külli merzûk" (10. bab), "yâ men hüve alâ külli şey'in kadîr" (78. bab); satırın yanında "isim danışmanın okuması" notu var. Artık 57 olgunun hepsi en az bir isme dayanıyor.
Gerekçe: Danışmanın okuması; her olgu bir isme dayanır (K-053).
Kim: danışman

**K-057 · 2026-12-08 · Özellik, rol ve isim zorunlu**
Bütün olgu atıflarında özellik, rol ve Esmâ dolduğu için şemada zorunlu oldu: kart atfında `ozellik` ve `rol` gerekli; Esmâ'dan ya isim (`esma`) ya da `esma_notu: isim bağlamda anılmıyor` yazılır, ikisinden tam olarak biri (`sema/ortak.schema.json`, `olgu_atiflari`). Kartsız yerde (`olgular/olgular.yaml`, `yerler`) özellik zaten zorunluydu; Esmâ da aynı kuralla zorunlu oldu; yer her zaman örnektir, rol yazılmaz. Doğrulayıcının bu iki uyarısı şema hatasına dönüştü ("'esma' ya da 'esma_notu' alanlarından tam olarak biri yazılmalı"). Esmâ sayfasında her ismin durumu (taslak, onaylı) görünür.
Gerekçe: Danışmanın kararı; köprünün taşıyıcısı olan alanlar eksik kalmasın.
Kim: danışman

**K-058 · 2026-12-08 · Cevşen ifadesi ismin manasını çağrıştırmalı; "Câil" kaldırıldı**
Esmâ sayfasında bazı isimlerin "Cevşen'de olguyla birlikte" ifadeleri ismin manasını çağrıştırmıyordu. Sebep: K-054'te "yâ men ceale…" ("…kılan") kalıbındaki dokuz ifadeye fiilin ism-i fâili olarak "Câil" yazılmıştı; "ceale" genel bir fiildir, ifadenin manası fiilde değil, kılınan şeydedir. Kural: isim, ifadede manayı taşıyan kelimeden okunur ve ifade o ismin manasını çağrıştırmalıdır; "ceale" (kılmak) gibi genel fiilden isim türetilmez. Manayı taşıyan fiil (yukallibu, yürsilu, yünezzilu, yuhyî, sahhara) ism-i fâile dönüşür (Mukallib, Mürsil, Münzil, Muhyî, Müsahhir). Uygulama: "Güneş'i kandil kılan" ve "Ay'ı nur kılan" → Münevvir; "her şeye bir kadr (ölçü) kılan" → Mukaddir. Yer, Yerküre'nin hareketi, dağlar, yıldızlar, erkek ve dişi, doğum ve nesil olgularındaki "ceale" ifadeleri çıkarıldı; yer ve Yerküre'nin hareketi bağlamdaki isimleriyle kaldı. "Câil" sözlükten çıkarıldı (44 isim). İsmi kalmayan dört olgu (dağlar, yıldızlar, erkek ve dişi, doğum ve nesil) danışmanın okumasını bekliyor.
Gerekçe: Danışmanın tespiti: bazı Cevşen ifadeleri altında yazıldıkları ismin manasını çağrıştırmıyor.
Kim: danışman

**K-059 · 2026-12-08 · "Kılan" ifadelerinin isimleri**
K-058 ile ismi kalmayan dört olgunun Cevşen ifadesindeki ismi danışman okudu: dağları kazık kılan (67. bab) → Kayyûm; gökte burçlar kılan (83. bab) → Bedî'; eşyayı çift kılan (67. bab) → Bârî; sudan beşer kılan (83. bab) → Hâlık. Bârî sözlüğe Cevşen'deki yeriyle girdi: "yâ Bârie'z-zerri ve'n-neseme" (79. bab); sözlükte 45 isim. Satırların yanında "isim danışmanın okuması" notu var. 57 olgunun hepsi yine en az bir isme dayanıyor.
Gerekçe: Danışmanın okuması (K-058'in istediği karar).
Kim: danışman

**K-060 · 2026-12-08 · İsim sözlüğü onaylı**
Danışman (ilahiyat ve Risale hakemi, K-041) isim sözlüğündeki 45 ismin tamamını onayladı: adları, İngilizce karşılıkları, Cevşen'deki yerleri ve notları (`esmalar/esmalar.yaml`, `durum: onayli`). Olgu atıflarının ve olgu sözlüğünün durumu ayrıdır; onlar taslak kalır.
Gerekçe: Danışmanın onayı.
Kim: danışman

**K-061 · 2026-12-09 · Bilim alanları Risale'nin adını andığı fenlerle eşlendi**
Olguların sekiz bilim alanı yalnız Risale'nin adını andığı fenlerle eşlendi. Fenler isim sözlüğünün sonundaki `fenler` bölümünde (`esmalar/esmalar.yaml`): her fen için metnin o fenni bir isme dayandırdığı ya da o fennin bir ismi tanıttırdığı yerler (isimler, birebir ifade, cümle kimliği; `cite` ile doğrulandı) ve karşılık geldiği bilim alanları. İsimlerdeki eski `fen` alanı buraya taşındı. Fen-isim bağı metnindir; fen-alan eşlemesi ekip okumasıdır.
- Biyoloji → fenn-i tıb (Şâfî: Yirminci Söz, Otuzikinci Söz; Hakîm-i Zülcelâl: Onüçüncü Söz, Meyve'den Altıncı Mes'ele; Hakem: Otuzuncu Lem'a) ve fenn-i nebâtât ile fenn-i hayvanat (Vâhid, Ehad, Kadîr: Âyetü'l-Kübrâ).
- Yer ve uzay → kozmoğrafya (Hakîm-i Zülcelâl: Otuzuncu Lem'a; Kadîr-i Zülcelâl ve Rubûbiyet: Otuzüçüncü Söz, Altıncı Pencere).
- Mekanik ve mühendislik → fenn-i makine (Hakem: Otuzuncu Lem'a; "makine-i Rabbâniye": Onüçüncü Söz).
- Kimya → fenn-i kimya (Hakem: Otuzuncu Lem'a).
- Optik ve dalgalar, termodinamik, bilgi ve sinyal: Risale'de adı anılan bir fen bulunamadı; eşlenmedi.
Hikmet (Hakîm) ve hendese (Adl, Mukaddir) fen olarak kayıtlı, sekiz alandan birine eşlenmedi. Yeni isim: Hakem (Cevşen'de fiille: "yâ men hakeme bi-tedbîrih", 81. bab); danışman onayladı (2026-12-09), sözlükteki 46 ismin hepsi onaylı. Veritabanında `fen_alan` tablosu; Maddi sayfasında "Bilim alanları ve Risale'nin fenleri" listesi, Esmâ sayfasında her ismin fenleri ve alanları.
Gerekçe: Danışmanın isteği; isim → olgu → yasa → fen → isim halkasının Risale'deki dayanağı.
Kim: danışman

**K-062 · 2026-12-09 · sunnah.com kimlikleri anahtarı beklemez; tema kartında misâl başına yazılır**
Tema kartlarında (K-038, K-047) sunnah.com kimliği misâl yerine yazılır: `vecheler[].yerler[]: {bolum, metin_id, sunnah: [bukhari:3572, muslim:2279c]}`. Kimlik API anahtarı olmadan bulunur: sunnah.com sayfası açılır, ravi ve hâdise (yer, kişi sayısı, olay) Risale'nin misâliyle karşılaştırılır; numara sayfanın "Reference" satırından harf ekiyle alınır (ör. `muslim:2279c`). Uyuşmayan ya da kimlik biçimi belirsiz kayıt (birleşik "Sahih Muslim 3006-3014", Muvatta'nın "Book 9, Hadith 2" gibi) yazılmaz, doğrulama notu düşülür. Metin, bab ve dereceler yine yalnız `hadis_al.py` ile gelir (K-024); sıhhat hükmü verilmez. İlk kart Su oldu (13 kimlik); danışman yöntemi uygun buldu (2026-12-09) ve dokuz tema kartının hepsi dolduruldu: 66 tekil kimlik (Buhârî, Müslim, Tirmizî, Ebû Dâvûd, İbn Mâce). Mişkâtü'l-Mesâbîh gibi sonraki derlemelerin kimlikleri yazılmaz; yalnız oradan bulunan rivayet kimliksiz kalır (danışman, 2026-12-09). Kimlik yazılmayan misâller ve uyuşmayan ayrıntılar her kartın doğrulama notlarında.
Gerekçe: Danışmanın isteği ("Kimlikler anahtarı beklemesin"); misâl başına kimlik, hangi rivayetin hangi misâli taşıdığını gösterir.
Kim: danışman

**K-063 · 2026-12-10 · Risale kartları Külliyat sırasıyla dizilir**
Risale-i Nur kartları sitede (Manevi) ve slaytlarda Külliyat'taki yerlerine göre dizilir: önce eser (Sözler, Mektubat, Lem'alar, Şualar, Mesnevî-i Nuriye, İşaratü'l-İ'caz, Lâhikalar, Tarihçe…), sonra kartın `yer.metin_id`'sindeki bölümler kitap sırasıyla (`ortak.risale_kart_sirasi`). Manevi sayfasında Risale kartları eser başlıkları altında toplanır. Olgular sayfasında bir olguyu anan Risale kartları da bu sırayla listelenir.
Gerekçe: Danışmanın isteği ("Risale-i Nur kartlarını risonurdaki sıraya uygun olarak diz"); taramanın sırası kartların sırası olur.
Kim: danışman

**K-064 · 2026-12-10 · Risale-i Nur merkezde: ayet ve hadiste Esmâ ve olgu Risale'den okunur**
Ayet ve hadis kartlarında olgu atıflarının ismi ve özelliği, Risale'nin o ayeti ya da hadisi anlattığı yerden okunur (`find_ayah` → bağlamında okuma → `cite`): isim Risale'deki birebir ifade ve cümle kimliğiyle yazılır (`{isimler, ifade, metin_id}`); ayetin meal sözünden okunan isimler bunlarla değiştirilir. Risale'nin ayeti anlattığı yer tefsir notu olarak da yazılır (K-044). Risale ayeti yalnız anıyor ve bir isim anmıyorsa bağlam kuralı (cümle → paragraf → bölüm) uygulanır; Risale ayete hiç değinmiyorsa not bunu söyler ve `esma_notu` kalır. Uygulama: 17 ayet kartına Risale tefsir notu yazıldı (Risale'nin anlattığı yeri yazılı kart 4'ten 21'e çıktı); 9 kartta Risale ayeti anmıyor (yalnız Hizbü'l-Kur'ân'da ya da hiç), not bunu söylüyor. Meal sözünden okunan bütün isimler kaldırıldı; bu yüzden yalnız Yâsîn 38'in mealinden gelen Azîz sözlükten çıktı (Risale bu ayeti anlattığı yerlerde Azîz demiyor). Asr ve Bürûc'u Risale cifirle bu asra bakan işaret olarak okuyor, maddi olguyu açıklamıyor; kartların kalması danışmanın kararına bırakıldı. Şems'in isimleri Onbirinci Söz taranınca yazılacak. Hadis tema kartlarında İşâret girişleri isim anmadığı için değişiklik yok. Aynı gün: Hafîz (Onuncu Söz, Cevşen bab 72) onaylandı; "îkazât-ı Sübhâniye"deki "Sübhâniye" isim olarak alınmaz.
Gerekçe: Danışmanın isteği ("Risale-i Nur'u merkeze almalısın; buna göre manevi esmaları ve maddi olguları belirlemelisin"; "Hafîz ok. Sübhâniye no.").
Kim: danışman

**K-065 · 2026-12-10 · Risale kartı köprü düzeninde: Hakikat ve Esmâ ← Temsil → Olgu**
Risale kartı köprünün kendisi gibi kurulur: sol uçta hakikat metnin kendi sözüyle (`hakikat.metin`, birebir) ve bağlamda anılan isimler (`hakikat.esma`); ortada hakikati akla yaklaştıran temsiller (`temsiller`: ad, tür, temsilin kendisi `metin`, metnin temsili hakikate uyguladığı yer `cozum`, metnin kendisinin kurduğu unsur eşlemesi `esleme`, çözümün andığı isimler `esma`, temsilin dayandığı ya da vardığı olgular `olgular`); sağ uçta olgular (değişmedi, K-049, K-051). Veçheler (ör. Besmele'nin altı sırrı) aynı üçlüyle (`vecheler[].hakikat`, `temsiller`, `olgular`). Temsil türü ayrılır: `beseri` (reis, asker, pâdişah) hakikate eşlenir; `fiziksel` (güneş ve ayna) aynı zamanda olgudur, en az bir olgu anar ve Faz 2'de yasaya bağlanır; fiziksel temsilin olgusu benzetmedir (`rol: ornek`). Eşleme yalnız metnin kendisi kuruyorsa yazılır ("Sen o seyyahsın; dünya bir çöldür", "Nasıl ki ... Öyle de ..."). Eski alanlar (`orijinal_ifade`, `temsil`, `hakikat.aciklama`, `vecheler[].metin`) bütün kartlar taşınınca şemadan, doğrulayıcıdan, siteden ve slaytlardan kaldırıldı. Veritabanında `temsil`, `temsil_esleme`, `temsil_olgu`, `esma_hakikat` tabloları; sitede kart üç sütunda (dar ekranda alt alta), veçheler kapalı gelir. Önce Birinci Söz kartı (`risale.besmele-sirlari`) taşındı: üç beşerî temsil (çöldeki yolcu ve kabile reisi, devlet nâmına asker, pâdişahın hediyesi) ve altı sır; yeni isimler Mâlik, Hâkim (`haakim`; `hakim` Hakîm'indir), Ganî (taslak); yeni olgular: ağacın meyvesine yönelmesi, kâinatın yardımlaşması. Kart içeriği değiştiği için `incelemede`ye alındı; danışmanın yeniden onayı bekleniyor. Öteki 22 kart, Birinci Söz onaylanınca taşınır.
Sonuç (aynı gün): danışman Birinci Söz kartını onayladı (`onayli`; Mâlik, Hâkim, Ganî onaylı) ve "aynen devam" dedi; öteki 22 kart aynı yapıya taşındı (durumları değişmedi, `taslak`). Her kartın hakikati, temsilleri, çözümleri ve eşlemeleri eklentiden birebir alındı ve `cite` ile denetlendi; metnin kurmadığı eşleme yazılmadı. Metnin saydığı öğeler (ör. Tohumlardaki İntizam'ın "on beş dil"i, Câzibe Kanunu'nun yedi maddesi, Kâinattaki Mizan'ın on misâli) eski K-032 veçhe parçaları yerine `hakikat.parcalar` alanına yazılır: hakikat metninden birebir ve sırayla parçalar (en az iki; doğrulayıcı denetler); kendi hakikati, temsili ya da olgusu olan bölümler veçhe olur. Rol okuması inceltildi: "Nasıl ki ... öyle de" diye yalnız benzetilen olgu `ornek`; metnin "Mâdem ... elbette" diye işleyişinden hüküm çıkardığı olgu `dayanak` (kudret sırları ve nurâniyet sırrı dayanak kaldı). Yeni olgu: sıcaklık dereceleri (Kudrete Nisbeten Müsâvât'ın zâtiye veçhesindeki temsil; termodinamik). Mün'im, Birinci Söz'de isim olarak anılmadığı için eklenmedi.
Gerekçe: Danışmanın gözlemi: eski kartta temsil alanında bir olgu cümlesi duruyordu, asıl temsiller yoktu, veçheler temsilsiz ve numaralı parçalar okumayı bölüyordu. Kartlar Faz 2'de maddi olgu ve yasalarla birleşip onları Esmâ ve hakikatlere bağlayacak; Risale temsil yöntemiyle uzak hakikatleri akla yaklaştırır, bu yüzden temsil kartın merkezinde durur. Metnin kurduğu eşlemeler bilgi çizgesinde temsil (analoji) kenarları olur.
Kim: danışman (yapı, eşleme kaynağı, temsil türü ve altı sırrın yeri kararları), uygulama Claude

**K-066 · 2026-12-10 · Temsilin çözümü maddi olguya varıyorsa kart açılır**
Danışman İkinci, Üçüncü, Dördüncü, Altıncı ve Yedinci Söz'ün köprü bakışıyla (K-065) yeniden ele alınmasını istedi. Bu Sözler'in temsîlî hikâyecikleri beşerî temsillerdir ve önceki taramada maddi dayanak yok (K-048) ya da olgular yalnız örnek (K-051) diye kartsız kalmıştı. Ölçüt şöyle okundu: temsilin çözümünde metin bir temsil unsurunu maddi bir olguya eşliyorsa ("Bütün vefiyât ... terhisâttır", "o darağacı ise; ölüm ve zevâl ... gece-gündüzün dönmesinde") ya da hakikati bir olgunun işleyişinden çıkarıyorsa ("Mâdem herşey elimizden çıkacak"), o olgu hakikatin dayanağıdır ve kart açılır; çözüm yalnız manevi unsurlara varıyorsa (hayat yolu, ibâdet, namaz, kabir) K-048 geçerlidir. Bu okumayla üç kart açıldı: `risale.iman-nazarinda-dunya` (İkinci Söz: iki yolcu, iki memleket; ölüm, doğum, sesler, dağ ve deniz; Tûbâ çekirdeği fiziksel temsil), `risale.emanetin-satisi` (Altıncı Söz: pâdişahın emânet çiftlikleri; Birinci ve Üçüncü Kâr veçhe; göz ve dil dayanak, çünkü hakikatin kendi konusu, benzetme değil), `risale.iki-tilsim-iki-ilac` (Yedinci Söz: yaralı asker, arslan ve darağacı; zevâlin seyri, tevekkül ve şükür veçhe; anneye sığınan çocuk fiziksel temsil). Altıncı ve Yedinci Söz'ün sekiz kartsız olgu yeri kartlara taşındı. Üçüncü ve Dördüncü Söz'de kart yok; kuyruklu yıldız (Üçüncü Söz) ve yirmi dört saat (Dördüncü Söz, gece ile gündüz) kartsız yer oldu. Yeni olgular: canlıların ölümü (Cevşen 61. bab, Hâlık), kuyruklu yıldız; annelerin şefkati insan annelerini de kapsar. İkinci Söz'ün "vefiyât terhistir" yeri `risale.zeval-terhistir` kartına da yer olarak eklendi.
Gerekçe: K-065 ile kart köprünün kendisi oldu; temsilin çözümünde metnin kurduğu temsil → olgu eşlemesi, manevi hakikati maddi olguya bağlayan köprünün ta kendisidir. Kart sayısı ölçüt değildir: çözümü olguya varmayan temsil kart olmaz.
Kim: danışman (yeniden ele alma isteği), okuma ve uygulama Claude; ölçüt ve üç kart danışman onayı bekliyor

**K-067 · 2026-12-10 · Manevi çekirdekler: dört maksat; Risale kartının ölçütü özlü hakikat ve temsil**
Risale kartı için "maddi dayanak" ölçütü (K-048, K-051) daraltıldı: her Söz'ün (ve taranan her bölümün) özlü hakikati ve onu akla yaklaştıran temsili kart olur; olgu kartın şartı değil, bilime köprüsüdür (olgusu olmayan kart henüz köprü değildir). Ayet ve hadiste K-048 şimdilik sürer. Manevi çizgenin çekirdekleri, Risale'nin kendi sayışıyla Kur'an'ın dört asıl maksadıdır: Tevhid, Nübüvvet, Haşir, Adâlet ile İbâdet (İşârâtü'l-İ'câz, Sûre-i Fâtiha; Türkçesi tercüme). Yeni kapalı sözlük `maksadlar/maksadlar.yaml` (şema `sema/maksad.schema.json`): her maksadın metindeki yeri ve anış sözleri (tevhid: tevhid, vahd, vâhid, ehadiyet, ehad-i; nübüvvet: nübüvvet, risalet, peygamber, resûl; haşir: haşir, haşr, âhiret, kıyamet; adâlet ile ibâdet: adâlet, ibâdet, ubûdiyet, namaz, kulluk). Risale kartı `maksad` alanıyla (maksatlar, birebir ifade, cümle kimliği) ya da `maksad_notu: maksat bağlamda anılmıyor` ile bağlanır; ikisinden tam olarak biri zorunlu; kartta en fazla iki farklı maksat; ifade maksadın anış sözlerinden biriyle başlayan bir kelime içermeli (doğrulayıcı). Maksat bağlamdan okunur: cümle, paragraf, bölüm. Sözlük iki kattan fazla olmaz; ikinci kat (`ust`, ör. namaz → adâlet ile ibâdet) yalnız birkaç kart ihtiyaç duyunca ve danışman kararıyla açılır; kartın kendi kavramları düğüm olmaz. K-051'in "bütün olguları örnek olan Risale kartı" uyarısı kalktı. Veritabanında `maksad.<kimlik>` düğümleri, `maksad_atif`, `maksad_ust`; sitede Maksatlar sayfası (her maksat, ona dayanan kartlar, onlardan olgulara ve isimlere giden yollar), Risale kartlarında maksat rozetleri, ana sayfada Esmâ'nın yanında "Maksatlar · çekirdek", ilişki haritasında altıgen düğümler. Pilot Birinci–Onuncu Söz: yeni kartlar `risale.ibadetin-ticareti` (Üçüncü Söz), `risale.namazin-kiymeti` (Dördüncü Söz), `risale.dunyanin-tilsimi` (Sekizinci Söz'ün özlü hakikati; `birden-her-sey` ayrı kalır); Dokuzuncu Söz'ün özlü hakikati `risale.kainat-saati`nde. 29 kartın 28'inde maksat yazılı (tevhid 6, haşir 16, adâlet ile ibâdet 9 atıf); İkinci Söz `maksad_notu`. Üçüncü, Dördüncü ve Sekizinci Söz'ün kartsız olgu yerleri kartlara taşındı. Akli köprüler (Üçüncü Söz'ün ihtimal hesabı, Dördüncü Söz'ün piyango karşılaştırması) Faz 2 notlarında.
Gerekçe: Danışmanın gözlemi: saf maddi olgu aranırsa esere haksızlık edilir; asıl kıymetli çıkarımlar manevidir, ama her manevi bilgi düğüm olursa çizge yönetilemez. Kur'an eserlerden ve fiillerden Esmâ'yı çıkarır ya da haşir ve tevhid gibi bir maksad-ı asliyeyi ispat eder (Sözler, Yirmibeşinci Söz, İkinci Şu'le, İkinci Nur); proje bu iki çıkışı Esmâ katmanı ve maksad sözlüğüyle kurar. Çekirdekleri metnin kendi sayışından almak yapıyı keyfî büyümeye kapatır; olgu → yasa köprüsü değişmez, Faz 2'de "yasa ← olgu ← kart → maksat" yolları sorgulanabilir.
Kim: danışman (ölçüt, çekirdekler, pilot onayı), uygulama Claude; anış sözleri ve bölüm düzeyinde okunan maksatlar danışman incelemesini bekliyor

**K-068 · 2026-12-10 · Maksad sözlüğünün ikinci katı: namaz**
"Adâlet ile İbâdet" maksadının altına ikinci kat düğümü olarak namaz açıldı (`maksadlar/maksadlar.yaml`, `ust: adalet-ibadet`, anış sözü "namaz"). Dayanak: Dokuzuncu Söz, Üçüncü Nükte (namaz bütün ibadet çeşitlerini içine alan nurlu bir fihristtir). İfadesi namazı anan dört kartın maksadı namaza taşındı: `iki-vazife`, `namazin-kiymeti`, `kainat-saati`, `tohumlardaki-intizam`; ibâdet, ubûdiyet ya da adâleti anan kartlar üst maksatta kaldı. Sitede ikinci kat, bağlı olduğu maksadın ardından içeri girintili gösterilir; ilişki haritasında üst maksada bağlanır.
Gerekçe: Pilotta namaz dört ayrı kartta (Beşinci, Dördüncü, Dokuzuncu Söz ve Onbeşinci Şuâ) maksat olarak anıldı; K-067'nin ikinci kat şartı (birkaç kartın ihtiyacı ve danışman kararı) sağlandı.
Kim: danışman (karar), uygulama Claude

**K-069 · 2026-12-10 · Ayet ve hadis kartı Risale merkezli (K-048'in yerine); kalıp taraması bırakıldı**
K-048'in ayet ve hadis için "maddi dayanak" ölçütü kaldırıldı. Yeni ölçüt: ayet ya da hadis kartı yalnız Risale-i Nur'un kendisinin açıkladığı (tefsir ettiği, anlattığı) ayet ya da hadis için açılır; Risale'nin geçerken andığı ayet ve hadis yalnız ilgili Risale kartının `kuran_atiflari` alanında kalır. Olgu kartın şartı değil, köprüsüdür (K-067 ile aynı). Ayet kartını ayrıca anlamlı kılan iki şey: Arapça kelime düzeyinde olgu vurgusu (Faz 2'de ayet → olgu → yasa bağının en ince yolu) ve Risale'nin aynı ayeti birkaç yerde açıklaması (kart o yerlerin buluştuğu düğüm). Hadiste Mu'cizât-ı Ahmediye tema kartları zaten Risale merkezlidir, kalır. Kalıp taraması (tefekkür, akıl, nazar, kasem; tezekkür, tedebbür, "e lem yerav" gibi toplanmayan kalıplar; Quranic Arabic Corpus ile denetim) bırakıldı; mevcut ayet kartlarının `konu` etiketleri gruplama için kalır. Risale'nin anmadığı dokuz ayet kartı `ayet_cikar.py` ile çıkarıldı: Âdiyât 1-6, Beled 1-4, Duhâ 1-3, İnşikâk 16-19, Müddessir 32-35, Secde 27, Târık 1-4, Târık 11-14, Zâriyât 7-9 (ayet kartı 31'den 22'ye); yalnız bu kartlarda anılan iki olgu (kıvılcım saçılması, kuru toprağın suyla canlanması) sözlükten çıktı (70'ten 68'e; Cevşen isimleri başka olgularda anıldığı için isim sözlüğü değişmedi). Asr ve Bürûc'u Risale açıklıyor; yeni ölçütle kart olarak kalırlar (maddi dayanaklarının olmaması artık çıkarma gerekçesi değildir).
Gerekçe: Danışmanın kararı: her şey Risale merkezli ele alınır; Risale kartları ilgili ayetlere zaten atıf yapıyor, ayrı bir ayet ya da hadis kartı yalnız Risale'nin açıkladığı yerde anlam taşır.
Kim: danışman (karar), uygulama Claude

**K-070 · 2026-12-10 · Taramada azıcık hızlanma: bölüm başına bir kart, Esmâ kalıtımı, hafif ayet kartı, kısa kayıt**
Doğruluğun çekirdeği (eklentiden birebir alıntı ve `cite`, cümle kimliği, olgunun rolü, doğrulama notu) değişmez; etrafındaki işçilik azaltılır:
1. **Bölüm başına bir kart.** Taranan bölümün özlü hakikati ve temsili tek kart olur (K-067). Ayrı kart yalnız kendi temsili olan yeni bir hakikat için açılır. Var olan bir kartın hakikati tekrar ediyorsa yalnız o kartın `yerler`ine yer eklenir; yeni kart ya da veçhe açılmaz. Metnin saydığı, temsili ve olgusu olmayan öğeler `hakikat.parcalar`a yazılır, veçhe olmaz.
2. **Esmâ kalıtımı.** Risale kartında olgu atfı kendi ismini (`esma`) ya da notunu (`esma_notu`) yazmamışsa, düzeyinin (kartın ya da veçhenin) hakikatinin isimleri ya da notu kalıtılır (`ortak.esma_kalit`; doğrulayıcı, veritabanı, site ve slaytlar kalıtılmış ismi kullanır, kart dosyası değişmez). Elle yalnız atfın bağlamında farklı bir isim anılan yerler yazılır. Şema: olgu atfında `esma` ile `esma_notu` birlikte yazılmaz (eski `oneOf` yerine `not`); ayet ve hadiste biri zorunlu kalır (K-057, doğrulayıcı denetler); kartsız yerlerde de zorunlu kalır. Taslak Risale kartlarında hakikatin isimleriyle birebir aynı olan 47 atıf ismi silindi (içerik değişmedi: kalıtılan isim aynıdır); onaylı Birinci Söz kartına dokunulmadı.
3. **Hafif ayet kartı.** Ayet kartı yalnız Risale'nin bir bölümü o ayetle açıldığında ya da ayeti açıkça tefsir ettiğinde açılır; bir suâlin ya da delilin içinde geçen ayet atıfta kalır. Kartta tefsir notu ve vurgu olur; aynı yeri anlatan Risale kartı varsa olgular orada yazılır, ayet kartında tekrar edilmez. Site, ayet kartında tefsir notunun cümle aralığıyla örtüşen yerleri olan Risale kartlarını "Risale kartı" diye gösterir (`ortak.risale_metin_idleri`, `ortak.araliklar_ortusur`; saklanan bir bağlantı değil, her derlemede cümle kimliklerinden çıkarılır). Bu ölçütle Onuncu Söz'ün Zeyli'nden açılan `ayet.nahl.77` çıkarıldı (Üçüncü Parça'nın suâlinde geçiyor); Yâsîn 77-83, Tekvîr 1 ve Tekvîr 10'un olguları `risale.ahiretin-dunyevi-nazireleri` kartında kaldı.
4. **Kısa kayıt.** CLAUDE.md'deki "Mevcut durum" sayıları her taramada güncellenmez; sayıların tek kaynağı Durum sayfasıdır. Tarama kaydında (`notlar/risale-taramasi.md`) bölüm satırı kısa tutulur.
Gerekçe: Danışmanın gözlemi: tarama çok ayrıntılı gidiyor, azıcık hızlanmalı. Zaman en çok her olgu atfı için ismin ayrı ayrı okunmasına, birbirini tekrar eden kart ve veçhelere, ayet kartında Risale kartındaki olguların tekrarına ve kayıt işine gidiyordu.
Kim: danışman (dört maddenin onayı), uygulama Claude

## K-071 · 2026-12-19 · Kart özü taşır, metin bağlantıda kalır (pilot: Birinci Söz)
Karar (pilot): Risale kartına metin kopyalanmaz. Hakikatin özü ekibin sözüyle tek cümledir (kartta `oz`, veçhede `hakikat.oz`); metnin kendi sözü yalnız kısa `anahtar` sözde kalır (2–8 kelime, `metin_id` aralığında birebir). Temsil ve çözüm metni yazılmaz: temsilin adı, eşlemesi ve yeri (`metin_id`, `cozum_id`) kalır. Olgu atfının özelliği birkaç kelimedir (Faz 2'de yasaya bağı taşıyan özellik, K-051); olgunun tanımı sözlükte. İsim ifadeleri (K-053) kısa oldukları ve ismin delili oldukları için kalır. Sitede her yer e-Risale'deki bölüm sayfasına bağlanır (`kaynaklar/erisale-adresleri.yaml`, `ortak.erisale_adresi`); anahtar söz sayfada işaretlenir (`#:~:text=`). Cümle düzeyinde adres yok: e-Risale'nin sayfa içi numaraları eklentinin cümle kimlikleriyle örtüşmüyor. Veçhenin özü sitede kapalı başlıkta görünür; kapalı liste kartın özlü dökümü olur. Şema iki biçimi de tanır (eski `metin` ya da yeni `anahtar`); doğrulayıcı yeni biçimde veçhe özünü ve anahtar sözü ister.
Gerekçe: Danışmanın gözlemi: hakikatin içine metnin kendisi, olgunun altına aynı örneklerin yeniden anlatımı giriyordu; metin zaten elimizde. Kopya doğrulamaya bir şey katmıyor (doğruluğu cümle kimliği sağlar), hacim katıyor ve özdeki mana ile güzellik kayboluyordu. Kamuya açık depoda uzun alıntı da azalır (K-020). Özün metne sadakatini hakem bağlantıdan okuyarak denetler; anahtar söz metnin kendi adlandırmasını korur.
Durum: yalnız `risale.besmele-sirlari` bu biçimde; danışman onaylarsa öteki Risale kartları ve şablon çevrilir, Mektubat taraması doğrudan bu biçimle yapılır.
Kim: danışman (karar ve anahtar söz isteği), uygulama Claude

<!-- Yeni kayıtları buraya ekleyin -->
