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

---

<!-- Yeni kayıtları buraya ekleyin -->
