# Risale taraması (K-045)

Manevi kanadın omurgası: Risale-i Nur Külliyatı Sözler'in Birinci Söz'ünden başlayarak sırayla okunur;
hakikatler, sırlar, düsturlar ve kanunlar özlü kartlarda toplanır, Risale'nin açıkladığı ayet ve hadisler
de kart olur. Bilim kanadı aynı toplamayı yasalar için yapar; iki düğüm bulutu Faz 2'de birleşir (K-040).

## Yöntem

1. **Yol haritası:** önce Sözler Fihristi'nde bölümün özeti okunur (`sozler/fihrist/soz-NN`); alıntı
   oradan değil, metnin kendisinden yapılır.
2. **Okuma:** bölüm eklentiyle baştan sona okunur (`read_section`); metin başka bir yere gönderiyorsa
   orası da okunur. Karta girecek her alıntı `cite` ile denetlenir.
3. **Kart birimi hakikattir:** bölümün dayandığı ortak hakikat tek kartta toplanır, sırları veçhe olur.
   Hakikat mevcut bir kartta varsa yeni kart açılmaz; yer o kartın `yerler` alanına eklenir.
4. **Ayet:** Risale ayeti açıklıyor ya da bir hakikate dayanak yapıyorsa ayet kartı açılır, tefsir notu
   o yerdir (K-044). Geçerken anılan ayetler yalnız Risale kartının `kuran_atiflari` alanında kalır.
5. **Hadis:** Risale'nin açıkladığı hadis kart olur (K-046); metin yazılmaz, kaynak e-Risale dipnotudur.
6. **Fiziksel olgular:** metinde temsil ya da örnek olarak geçenler Risale kartının `olgular` alanına
   yazılır; Durum sayfasında toplanır ve bilim kanadının yasa sırasını besler.
7. **Kayıt:** her bölüm aşağıdaki tabloya işlenir.

## Kayıt

| Bölüm | Hakikat kartı | Ayet kartı | Hadis kartı | Yer eklenen kart | Yalnız atıfta kalan ayetler |
|---|---|---|---|---|---|
| Birinci Söz (ve Ondördüncü Lem'a'nın İkinci Makamı) | `risale.besmele-sirlari` | Fâtiha 1, Fâtiha 5, Rûm 22 | `hadis.rahman-suretinde-insan` | `risale.dort-yuz-bin-taife` (Üçüncü Sır) | Bakara 60, Enbiyâ 69, Neml 29-30, Nahl 60, Şûrâ 11, Rûm 27 |
| İkinci Söz | `risale.imandaki-saadet` | Bakara 3 | — | — | — |
| Üçüncü Söz | `risale.ibadetin-saadeti` | Bakara 21 | — | — | — |
| Dördüncü Söz | `risale.namaz-bileti` | — (Nisâ 103 Fihrist'te; kartı Yirmibirinci Söz'de açılacak) | `hadis.namaz-dinin-diregi` | — | Nisâ 103 (Fihrist) |
| Beşinci Söz | `risale.iki-vazife` | Nahl 128 | — | — | — |

Not: Bakara 3 ve 21'i İşârâtü'l-İ'câz ayrıca tefsir eder; tarama oraya gelince bu ayet kartlarına not eklenir.

Sıradaki: Altıncı Söz.
