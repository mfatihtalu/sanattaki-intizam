# Ayet derlemesi: düşünme, akletme, bakma davetleri ve yeminler

Kayıt: K-012 · 2026-12-04 · danışman (Claude ile)

Bu not, "Kur'anî hakikatler" bölümündeki 66 ayet kartının nasıl toplandığını anlatır: hangi kalıplar
arandı, hangi ayetler alındı, hangileri neden dışarıda kaldı, sırada ne var.

## Yöntem

1. `python araclar/ayet_tara.py --kart-durumu` Tanzil metnini (`veri/tanzil/quran-uthmani.txt`)
   harekesiz hâle getirip (`ortak.arapca_sade`) kalıpları arar. Sonuç `ciktilar/aday_ayetler.csv`
   dosyasına yazılır; `kart` sütunu adayı kapsayan kartı gösterir (boşsa karta girmemiştir).
2. Sure başlarındaki besmele (Tanzil 1. ayete ekler) eşleştirmeden önce ayrılır (`ortak.besmeleyi_ayir`).
   Slaytta da besmele ayet metninden ayrı, ortada ve küçük gösterilir. Metin değiştirilmez, yalnız bölünür.
3. Liste bir **aday** listesidir. Konuşanın kim olduğu ve "ve"nin gerçekten yemin vav'ı olup olmadığı
   elle karara bağlandı. Pasajlar (ör. Şems 1-10) bağlam bütünlüğüne göre kuruldu.

| Kalıp | Ne arar | Aday |
|---|---|---:|
| `tefekkur` | efelâ / e-fe-lem / e-ve-lem + tefekkür fiili | 3 |
| `akil` | aynı soru + akıl fiili (ta'kılûn) | 15 |
| `nazar` | aynı soru + nazar fiili (yenzurûn) | 3 |
| `basar` | aynı soru + basar fiili (tubsirûn) | 4 |
| `la_uksimu` | "lâ uksimu" | 8 |
| `tallahi` | "tallâhi" | 9 |
| `lamruk` | "le'amruke" | 1 |
| `rab` | "fe lâ ve rabbike", "fe ve rabbike", "belâ ve rabbî", "î ve rabbî" | 7 |
| `vav_kasem` | ayet başında "ve" + mecrur isim (aşağıdaki kurallarla) | 54 |
| **Toplam** | | **104** |

**Vav-ı kasem kuralları.** Ayet başındaki "ve" çoğu zaman bağlaçtır. Aday sayılması için ayet,
besmele, kesik harf (ör. Kâf, Sâd) veya "kellâ" atlandıktan sonra "ve" + kesreli isimle başlamalı
ve şu koşullardan biri sağlanmalı:

- (a) ayet numarası en çok 2 (sure başı yemini),
- (b) önceki iki ayetten biri yemin,
- (c) ayet "kellâ" ile başlıyor,
- (d) en çok beş kelimelik kısa bir "ve'l-..." ayeti ve ardından başka bir yemin ya da yemin cevabı geliyor.

"ve'llezî", "ve'lletî" gibi ilgi zamirleri dışlandı (Şuarâ 81-82 ve A'lâ 3-4 bu yüzden yanlış aday
olmaktan çıktı).

## Alma ve dışlama kuralı

- **Alındı:** Allah'ın yemin ettiği ayetler ve Peygamber'e "de ki: ... Rabbime andolsun" diye
  emredilen yeminler (Yûnus 53, Sebe 3, Teğâbün 7). Düşünme, akletme ve bakma sorularında soruyu
  soran Allah veya vahyi tebliğ eden peygamberdir.
- **Dışlandı (9 aday):**
  - Kıssalarda aktarılan kişilerin kendi yeminleri ("tallâhi"):
    - Yûsuf 73, 85, 91, 95: Hz. Yûsuf'un kardeşleri ve ailesi,
    - Şuarâ 97: cehennem ehli,
    - Sâffât 56: cennet ehli,
    - Enbiyâ 57: Hz. İbrahim'in putlara karşı yemini. Konuşan bir peygamber olsa da yemin vahiyle
      emredilmiş değil, kıssada aktarılmış. Sınır vakaydı; danışman dışarıda kalmasına karar verdi.
  - Zuhruf 51 "efelâ tubsirûn": soruyu Firavun soruyor.
  - Zilzâl 2: kural (a) yüzünden yanlış aday. "ve" burada bağlaç, yemin yok.
- Kalan 95 aday bir karta girdi.

## Kartlar ve gruplar

| Grup (konu etiketi) | Slayt başlığı | Kart |
|---|---|---:|
| `tefekkür` | Hiç düşünmez misiniz? | 3 |
| `akıl` | Hiç akletmez misiniz? | 15 |
| `nazar` | Hiç bakmaz mısınız? | 7 (Mülk 3-4 dahil) |
| `kasem` | Üzerine yemin edilenler | 41 |

- Grup, kartın `konu` listesindeki etiketten belirlenir. Birden çok etiket varsa öncelik
  kasem > tefekkür > akıl > nazar sırasıyla verilir. Bölüm içinde gruplar sunum sırasıyla, kartlar
  mushaf sırasıyla dizilir; gruplar ayrı tablo slaytı almaz.
- Yemin kartlarında ek `konu` etiketleri, yemin edilen şeyin kategorisidir:
  - gök ve gök cisimleri, zaman, yer ve mekân, bitki ve canlılar, insan ve nefs,
  - kitap ve yazı, melekler ve rüzgârlar, ahiret, görünen ve görünmeyen âlem, Rab.
- Yemin kartlarında `anahtar_kelimeler` yalnız **yemin edilen şeyleri** içerir; yeminin cevabı
  `oz` ve `meal` alanlarındadır.
- "e-ve-lem / e-fe-lem" soruları `yapi: efela_daveti` altında toplandı ve kartta doğrulama notuyla
  işaretlendi.

Bütün kartlar `taslak` durumunda:

- Mealler `calisma_meali`; Diyanet mealiyle karşılaştırma notu her kartta açık.
- Üç tefsir notu yeri (Taberî, Râzî, Elmalılı) boş (`not: null`).
- "Lâ uksimu" kartlarında "lâ"nın te'kid mi, red mi olduğu tefsirden kontrol edilecek.

## Kapsam dışı (henüz toplanmadı)

- **Örtük yeminler:** "ve le-kad", "le-..." ile gelen lâm-ı kasem (yemin edatı açıkça yok).
- **Aynı ailenin başka kalıpları:**
  - "efelâ tezekkerûn" (tezekkür),
  - "efelâ yetedebberûn" (tedebbür),
  - "e lem yerav / e lem tera" (hiç görmediler mi),
  - "seyrû fi'l-ard",
  - "li kavmin ya'kılûn / yetefekkerûn" (düşünen bir kavim için ayetler).

  Bunlar ayrı kalıplar olarak `ayet_tara.py`'ye eklenebilir.
- **Biçimbilimsel doğrulama:** Quranic Arabic Corpus'un etiketleriyle (vav-ı kasem, fiil kökü)
  denetim. Harekesiz düzenli ifade yaklaşımının kaçırdığı ve yanlış yakaladığı ayetleri ölçmek için
  öğrencinin bağımsız teknik görevi olarak duruyor.
