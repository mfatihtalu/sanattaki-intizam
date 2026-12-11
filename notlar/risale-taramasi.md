# Risale taraması (K-045)

Manevi kanadın omurgası: Risale-i Nur Külliyatı Sözler'in Birinci Söz'ünden başlayarak sırayla okunur;
hakikatler, sırlar, düsturlar ve kanunlar özlü kartlarda toplanır, Risale'nin açıkladığı ayet ve hadisler
de kart olur. Bilim kanadı aynı toplamayı yasalar için yapar; iki düğüm bulutu Faz 2'de birleşir (K-040).

## Yöntem

1. **Yol haritası:** önce Sözler Fihristi'nde bölümün özeti okunur (`sozler/fihrist/soz-NN`); alıntı
   oradan değil, metnin kendisinden yapılır.
2. **Okuma:** bölüm eklentiyle baştan sona okunur (`read_section`); metin başka bir yere gönderiyorsa
   orası da okunur. Karta girecek her alıntı `cite` ile denetlenir.
3. **Kart ölçütü özlü hakikat ve temsildir (K-067; eski maddi dayanak ölçütü K-048 yerine):** taranan her bölümün
   özlü hakikati ve onu akla yaklaştıran temsili kart olur, köprü düzeninde ve maksadıyla (K-065). Olgu kartın şartı
   değil, bilime köprüsüdür; rolü `dayanak` ya da `ornek` (K-051). Kart açılmayan bir yerde geçen olgu, olgu
   sözlüğünde olgunun `yerler` listesine yazılır (bölüm, cümle kimliği, özellik).
4. **Kart birimi hakikattir; bölüm başına bir kart (K-070):** bölümün dayandığı ortak hakikat tek kartta toplanır.
   Ayrı kart yalnız kendi temsili olan yeni bir hakikat için açılır. Hakikat mevcut bir kartta varsa yeni kart ya da
   veçhe açılmaz; yer o kartın `yerler` alanına eklenir. Kendi hakikati, temsili ya da olgusu olan kısım veçhe olur;
   metnin saydığı, temsili ve olgusu olmayan öğeler `hakikat.parcalar`a yazılır.
5. **Ayet (K-069, K-070):** Risale'nin bir bölümü ayetle açılıyorsa ya da ayeti açıkça tefsir ediyorsa ayet kart olur,
   tefsir notu o yerdir (K-044). Geçerken, bir suâlin ya da delilin içinde anılan ayet yalnız Risale kartının
   `kuran_atiflari` alanında kalır. Ayet kartı hafiftir: tefsir notu ve vurgu; aynı yeri anlatan Risale kartı varsa
   olgular orada yazılır (site ayet kartında o Risale kartını gösterir).
6. **Hadis (K-069):** Risale'nin açıkladığı hadis kart olur (K-046); metin yazılmaz, kaynak e-Risale dipnotudur.
7. **Olgular (K-049, K-051):** metnin vurguladığı maddi olgular olgu sözlüğüne (`olgular/olgular.yaml`) bir kez
   yazılır, kart `olgular` alanıyla cümle kimliğini vererek atıf yapar. Her atıfta ve her kartsız yerde metnin olguda
   vurguladığı **özellik** yazılır (`ozellik`); kartta ayrıca `rol` (dayanak | ornek). Faz 2'de olgudan yasaya bağ bu
   özellik üzerinden kurulur. Olgular sayfasında toplanır ve bilim kanadının yasa sırasını besler.
   **Esmâ (K-053):** her olgu bir isme dayanır. Olguyu yazmadan önce bağlamda (cümle → paragraf → bölüm) metnin
   andığı ismi bul; atfa ve kartsız yere `esma` (isimler, birebir ifade, cümle kimliği; `cite` ile doğrula) yaz,
   özelliği o ismin işi olarak oku. Metin bir isim anmıyorsa `esma_notu: isim bağlamda anılmıyor`. Risale kartında
   atıf düzeyinin hakikatindeki ismi kalıtır (K-070): ismi yalnız atfın bağlamında farklı bir isim anılıyorsa yaz.
   Yeni olguda ya da yeni isimde Cevşenü'l-Kebîr'e de bak (K-054, K-055): olgu ya da olguda görünen iş orada anılıyorsa ifadeyi ve
   çağırdığı ismi olgunun `cevsen` listesine, yeni ismin Cevşen yerini sözlüğe yaz.
8. **Kayıt:** her bölüm aşağıdaki tabloya kısa bir satırla işlenir; CLAUDE.md'de yalnız "sıradaki" güncellenir (K-070).

## Kayıt

| Bölüm | Hakikat kartı | Ayet kartı | Hadis kartı | Yer eklenen kart | Kartsız olgu yeri (K-051) | Yalnız atıfta kalan ayetler |
|---|---|---|---|---|---|---|
| Birinci Söz (ve Ondördüncü Lem'a'nın İkinci Makamı) | `risale.besmele-sirlari` (onaylı) | Fâtiha 1 (onaylı), Rûm 22 | — (Rahmân sûreti hadisi: maddi dayanak yok, K-048) | `risale.dort-yuz-bin-taife` (Üçüncü Sır) | — | Bakara 60, Enbiyâ 69, Neml 29-30, Nahl 60, Şûrâ 11, Rûm 27 |
| İkinci Söz | `risale.iman-nazarinda-dunya` (K-066: ölüm terhis, doğum askere alınma, sesler zikir; c042–c053) | — | — | `risale.zeval-terhistir` (c044) | — | Bakara 3 |
| Üçüncü Söz | `risale.ibadetin-ticareti` (K-067: iki asker ve iki yol; maksat adâlet ile ibâdet, haşir) | — | — | — | — (kuyruklu yıldız karta taşındı, K-067) | Bakara 21 |
| Dördüncü Söz | `risale.namazin-kiymeti` (K-067: iki hizmetkâr ve yirmi dört altın; maksat adâlet ile ibâdet, haşir) | — | — ("Namaz dinin direğidir"; K-048) | — | — (yirmi dört saat karta taşındı, K-067) | Nisâ 103 (Fihrist) |
| Beşinci Söz | `risale.iki-vazife` | — | — | — | — | Nahl 128 |
| Altıncı Söz | `risale.emanetin-satisi` (K-066: Birinci ve Üçüncü Kâr veçhe) | — (Tevbe 111: maddi dayanak yok, K-048) | — | — | — (dört yer karta taşındı, K-066) | Tevbe 111 |
| Yedinci Söz | `risale.iki-tilsim-iki-ilac` (K-066: zevâlin seyri, tevekkül, şükür veçhe) | — | — | `risale.zeval-terhistir` (c073) | — (dört yer karta taşındı, K-066) | Bakara 117, Bakara 156; Âl-i İmrân 114, Lokmân 33 (Fihrist) |
| Sekizinci Söz | `risale.dunyanin-tilsimi` (K-067: iki kardeş, kuyu, ağaç, arslan, ejderha; c143–c173); `risale.birden-her-sey` (bir şeyden her şey, her şeyden bir şey; c161–c163) | — (Bakara 255, Âl-i İmrân 19: maddi dayanak yok, K-048) | — ("Ene inde zanni abdî bî": maddi dayanak yok, K-048) | — | ses (havanın dalgalarında kelimelerin temessülü; gece ile gündüz yeri K-067 ile karta taşındı) | Bakara 255, Âl-i İmrân 19, Hûd 56 |
| Dokuzuncu Söz | `risale.kainat-saati` (gece-gündüz, yıl, insan ömrü ve dünyanın ömrü büyük saatin milleri; Dördüncü Nükte, Beşinci Nükte c028–c031) | Rûm 17-18 | — ("Sübhâne Rabbiye'l-azîm / a'lâ": maddi dayanak yok, K-048) | — | Güneş (ikindide batışa meyli), yıldızlar (misafirhanenin lambaları) | Fâtiha 5, Fâtiha 6, En'âm 76, Bakara 117, Bakara 32 |
| Onuncu Söz (Sûretler, Mukaddime, On iki Hakikat, Hâtime; Zeyl ayrı) | `risale.kainat-nakkassiz-olmaz` (Mukaddime, Birinci İşâret); `risale.esma-ahireti-ister` (On iki Hakikat'in kapıları); `risale.bahar-hasri` (Dokuzuncu Hakikat); `risale.hafiziyet` (Yedinci Hakikat); `risale.zeval-terhistir` (Altıncı Hakikat, Yedinci Esâs) | Rûm 50 | — ("Levlâke", "Dünya âhiretin mezraasıdır": maddi dayanak yok, K-048) | `risale.birden-her-sey` (Mukaddime c050), `risale.kainattaki-mizan` (Üçüncü Hakikat c016), `risale.kudrete-nisbeten-musavat` (Hâtime c027–c033); Hâtime'deki kudret sırları kartlarda zaten vardı | güneşin ziyâsı (Mukaddime, İkinci İşâret), bitkilerin dikenleri (Altıncı Sûret hâşiyesi) | İsrâ 44, Bakara 117, Lokmân 13, Lokmân 28, Nahl 60, En'âm 149, Yâsîn 78-79, Hac 1-2, Nisâ 87, İnfitâr 13-14, Zilzâl 1-8, Kâria 1-11, Nahl 77 |
| Onuncu Söz'ün Zeyli (Birinci–Beşinci Parça) | `risale.ahiret-hayatin-esasi` (Birinci Parça, Birinci Nokta); `risale.erkan-hasre-sehadet` (Birinci Parça, İkinci Nokta); `risale.hayat-erkani-isbat-eder` (İkinci Parça); `risale.hasr-bir-anda` (Üçüncü Parça); `risale.ahiretin-dunyevi-nazireleri` (Dördüncü Parça); `risale.ahiret-dunya-kadar-kati` (Beşinci Parça) | Yâsîn 77-83, Tekvîr 1, Tekvîr 10 (Rûm 17-18 ve Rûm 50'ye not eklendi) | — | `risale.bahar-hasri` (beş yer), `risale.esma-ahireti-ister` (Birinci Parça c044, Beşinci Parça), `risale.hafiziyet` (Birinci Parça c094, Dördüncü Parça c046) | — | Tekvîr 1, Hac 1, Zilzâl 1, İnfitâr 1, İnşikâk 1, Nebe 1, Gâşiye 1, Ra'd 16, Yâsîn 29, Nahl 77 (suâlin içinde; K-070), A'râf 172, Bakara 117 |
| Onbirinci Söz | `risale.alem-sarayi` (K-070: tek kart; âlem sarayı temsili, "hayatın gayesi" veçhesi) | — (Şems 1-10'a iki not; olguları Risale kartına geçti) | — | — | — | Fâtiha 5, Bakara 285 |
| Onikinci Söz | `risale.iki-hikmet` (Birinci Esâs: murassa' Kur'ân temsili; İkinci–Üçüncü Esâs temsilsiz, veçhe olmadı), `risale.kuranin-ulviyeti` (Dördüncü Esâs: sultanın iki hitabı, âyine ve pencere) | `ayet.bakara.269` (Söz onunla açılır) | — | — | — | Lokmân 27 (Türkçe anış), Âyetü'l-Kürsî, En'âm 59, Âl-i İmrân 26, A'râf 54, Hûd 44, İsrâ 44, Lokmân 28, Ahzâb 72, Enbiyâ 104, Zümer 67, Haşr 21, Kâf 16 |
| Onüçüncü Söz | `risale.ilm-i-muhitin-kelami` (Birinci Makam: gaybî ağaç temsili; veçheler âdet perdesi, şiirden istiğnâ), `risale.imandaki-lezzet` (İkinci Makam ve Hâşiye: darağacı ve piyango; veçheler hapis ibâdeti, zevâl-i lezzet; Zeyl ve "sulh" mektubu temsilsiz), `risale.fenler-haliki-tanittirir` (Meyve'den Altıncı Mes'ele: altı fen, altı temsil; fenn-i iâşe, askerî, elektrik fen sözlüğüne), `risale.hava-sahifesi` (Hüve Nüktesi; yeni olgular `uzuvlarin-tenasubu`, `uzaktan-haberlesme`) | `ayet.isra.82`, `ayet.yasin.69` (Birinci Makam onlarla açılır), `ayet.ihlas.1` ("Hû" nüktesi) | — | `risale.imandaki-lezzet` (Hâşiye c034, Altıncı Mes'ele c028–c029) | — | İsrâ 44, Enbiyâ 104, A'râf 54, Yâsîn 53, Cum'a 1, Nahl 60, Enfâl 24, En'âm 95, Âl-i İmrân 6 ve 18, Zümer 67, Ra'd 2 ve 16, Kehf 1, Hadîd 4, Bakara 32, Tevbe 129, Hûd 14 |
| Ondördüncü Söz | `risale.hakaikin-nazireleri` (beş mes'ele ve Hâtime veçhe: altı gün, kitâb-ı mübîn, küllî tesbih ve çınar, güneş nazîresi, şikâyetin hikmeti, iki köylü), `risale.zelzele-emir-tahtinda` (Zeyl: tüfek ve barut; yeni olgu `gunes-firtinasi`) | `ayet.hud.1`, `ayet.araf.54`, `ayet.enam.59`, `ayet.zilzal.1-5` (Yâsîn 77-83'e not) | — (meleklerle ilgili hadis Türkçe anılıyor, dipnot yok) | `risale.zelzele-emir-tahtinda` (Hâtime c043–c049) | — | Yâsîn 12, Sebe 3, İsrâ 44, Sâd 18, Ahzâb 72, Bakara 117 ve 77, Nahl 77 ve 60, Kâf 16, Meâric 4, Zümer 67 ve 62, Enfâl 24 ve 25, Hadîd 4, Sâffât 96, Kehf 39, İnsân 30, Âl-i İmrân 185, Bakara 32 |
| Onbeşinci Söz | `risale.recm-i-seyatin` (kanun-u mübâreze; veçheler: semâvât sekeneleri, arz ile semâ, arz semere ve çeşme, şahaplar ve kale burçları; yeni olgu `sahaplar`), `risale.kuran-kelamullahtir` (Zeyl = Yirmialtıncı Mektûb Birinci Mebhas: sâhibü'l-yed, yıldız böceği, uzaktan bakmak; yeni olgu `uzakligin-kucultmesi`) | `ayet.mulk.5`, `ayet.rahman.33-35`, `ayet.kaf.18-24` | — | `risale.goklerin-sukuneti` (Üçüncü Basamak c001–c004) | — | Ra'd 16, Nahl 60, Tahrîm 4, Mü'minûn 97, Bakara 32, İsrâ 44, Fussilet 36, Zümer 32, Kâf 1, Hûd 44, Şems 11-15, Enbiyâ 87, Yûsuf 46, A'râf 204 |
| Onaltıncı Söz | `risale.ehadiyet-ve-kurbiyet` (Birinci Şuâ: güneşin timsâlleri; veçheler: kurbiyet ve bu'diyet (güneş; kumandan ve nefer), namazın mi'râcı (bayrama giden nefer)), `risale.model-ve-iade` (İkinci Şuâ: terzinin modeli; mevsimler ve bahar dayanak), `risale.kanun-ve-suzuz` (Küçük Bir Zeyl: temsilsiz, beş yol parça; yeni olgular `meyvenin-aksamasi`, `simalarin-farkliligi`) | `ayet.yasin.77-83`'e üç not (açılış, İkinci ve Üçüncü Şuâ) | — (yetmiş bin hicâb hadisi Türkçe anılıyor, dipnot yok) | — | — | Yâsîn 53, Neml 88, Secde 7, Nahl 77 ve 60, Hûd 56, Kâf 16, Meâric 4, Bakara 117, Fâtiha 5, Bakara 32 ve 286, Âl-i İmrân 8 |
| Onyedinci Söz | `risale.dunyadan-firak` (Birinci Makam: şehid nefer ve kurban; veçheler ihtiyarlık, dostların gidişi, dünyanın mâhiyeti (âyineler mecmuası, misâfirhâne), Zeyl'deki İbrahim Aleyhisselâm'ın Na'yi (her fânîde bâkîye iki yol)), `risale.cuz-i-ihtiyari-ve-tevekkul` (Zeyl, Fârisî Münâcât: asker ve devlet; yıldız böceği ve bal arısı) | `ayet.kehf.7-8`, `ayet.enam.32`, `ayet.enam.76` | — | `risale.emanetin-satisi` (İkinci Makam ticaret beyti; Münâcât c110–c114), `risale.iman-nazarinda-dunya` (İkinci Levha), `risale.goklerin-sukuneti` (Yıldıznâme); `risale.dunyadan-firak` yerleri: Siyah Dut, Esmâ Münâcâtı | `ruzgar` (Barla Yaylası c062–c065) | — (A'râf 156'ya benzeyen söz eklentide ayet işaretli değil) |
| Onsekizinci Söz | `risale.nimette-fahir-yok` (Birinci Nokta: çekirdek ve çubuk), `risale.her-seyde-husun` (İkinci Nokta: bahar yağmuru; hüsn-ü bizzat ve bilgayr; yeni olgular `kar`, `avci-ve-av`), `risale.husn-u-sanat-ve-risalet` (Üçüncü Nokta: hilkat ağacının meyvesi; yeni olgu `canlilarin-guzelligi`) | `ayet.ali-imran.188`, `ayet.secde.7`, `ayet.ali-imran.31` | — | — | — | Âl-i İmrân 19, Fetih 29 (İkinci Makam yazılmamış; sondaki Fârisî münâcâtta kart yok) |
| Ondokuzuncu Söz | `risale.risalet-i-ahmediye` (üç muarrif; temsiller: küçük âdet, küçük yalan, merak ve haber (ay ve arzın dönmesi örnek); veçhe: duâ ve saâdet-i ebediye) | `ayet.nuh.16` (yeni), `ayet.yasin.38`'e not | — (Onüçüncü Reşha'daki "Leyse fi'l-imkân" geçerken) | `risale.iman-nazarinda-dunya` (Dördüncü Reşha), `risale.iki-hikmet` (Ondördüncü Reşha; güneş olgusu örnek) | — | Necm 4, Tekvîr 1, İnfitâr 1, Kâria 1 |
| Yirminci Söz | `risale.cuzi-hadise-kulli-dustur` (Birinci Makam: cüz'î hâdise küllî düsturun ucu; veçhe: taşların itaati, âşık temsili; olgular pınar, köklerin taşı delmesi, dağlar, ırmakların kaynağı (yeni) dayanak), `risale.mucizat-i-enbiya` (İkinci Makam: mucizeler beşer terakkisinin hududunu çizer; veçheler: fenlerin isimlere dayanışı, Kur'ân'ın vazifesi (gezegenler, sinek dayanak; elektrik lambaları örnek), din imtihandır (madene ateş temsili; madenlerin erimesi (yeni) örnek)) | `ayet.bakara.34`, `ayet.bakara.67`, `ayet.bakara.74` (yeni); `ayet.mucizeler`'e sekiz veçhe (Mûsâ'nın asâsı, Îsâ'nın şifası, telyîn-i hadîd, Taht-ı Belkıs, dağların tesbihi (yankı, yeni olgu), kuş dili, İbrahim'in ateşi, ta'lim-i esmâ); `ayet.enam.59`'a not | — (Nil, Dicle, Fırat rivayeti Türkçe anılıyor) | — | `elektrik-lambalari` (İkinci kısım, Nûr âyetinin elektriğe remzi) | Bakara 31, 32; Yâsîn 68; Sâd 20, 38; Enbiyâ 82; Meryem 17; Mülk 15; İsrâ 88; Burûc 4–8; Yâsîn 41–42; Nûr 35; Hac 73 |
| Yirmibirinci Söz | `risale.namaz-usandirmaz` (Birinci Makam: namaz usandırmaz; temsil ekmek, su, hava (günlük ihtiyaçlar, yeni olgu, örnek); veçheler: yalnız bugünü düşün (sersem kumandan), namazın ücreti (yüz liralık hediye), her günün âlemi (âyine (aynanın rengi, yeni olgu), elektrik lambası, hurma çekirdeği; hepsi örnek)), `risale.vesvesenin-mahiyeti` (İkinci Makam: vesveseyi cehil çağırır, ilim kovar; veçheler: mücâveret zarar vermez (taharet ve necâset, füccâr ve ebrâr), zâtî imkân yakîni bozmaz (güneş örnek, deniz dayanak)) | `ayet.nisa.103`, `ayet.muminun.97-98` (yeni) | — ("Namaz dinin direğidir", "Ed-dînu yüsrün" ve istiâze geçerken) | `risale.namazin-kiymeti` (Beşinci Îkaz'ın iki mâdeni), `risale.iki-vazife` (serçe kuşu misali); `risale.cuzi-hadise-kulli-dustur`'a İkinci Nükte yeri | — | Nûr 35 |
| Yirmiikinci Söz | `risale.tevhid-i-hakiki` (Birinci Lem'a'nın tevhid-i hakîkîsi; temsiller: çarşıdaki mallar, Birinci Makam'ın hikâye-i temsîliyesi (iki adam ve saray gibi âlem; eşlemeler hâşiyelerden); veçheler: esbâb perdedir (âyinenin iki yüzü, Azrâil ve hastalıklar), zîhayattaki Ehadiyet, mutlak icraat (asmanın salkımları, yeni olgu), teâvün ve iâşe (Güneş, süt), en ednâ mahlûka rubûbiyet (tarla ve tohum), vahdette sühûlet (meyvedâr ağaç, ordu), zevâl bekâya şehâdet (ırmak kabarcıkları)) | `ayet.ibrahim.25`, `ayet.zumer.62-63` (yeni) | — (Hâtime ve Onbirinci Lem'a'daki iktibaslar geçerken) | `risale.birden-her-sey` (İkinci Lem'a), `risale.kainat-nakkassiz-olmaz` (Dördüncü ve Beşinci Lem'a), `risale.dort-yuz-bin-taife` ve `risale.bahar-hasri` (Altıncı Lem'a), `risale.risalet-i-ahmediye` (Onbirinci ve Onikinci Lem'a) | `havanin-zerreleri`, `topraktan-bitkiler` (Dördüncü Lem'a'nın pencereleri) | Haşr 21, Yâsîn 83, Hicr 21, Hûd 56, Rûm 50, Talâk 3, Nahl 60, Mülk 3, İhlâs 1–2, Âl-i İmrân 18 |
| Yirmiüçüncü Söz | `risale.iman-intisabdir` (Birinci Mebhas: îmân intisabdır; temsil antika san'at; veçheler: îmân nurdur (köprü ve cep feneri; fırtına, zelzele, bulut ve yağmur, ölüm dayanak), îmân kuvvettir (gemideki yük), îmân insanı insan eder (ağlayan çocuk; yavruların gelişimi, yeni olgu), duânın cevabı (hasta çocuk ve hekim; yağmur namazı dayanak, tutulmalar örnek, yeni olgu)); `risale.ahsen-i-takvim` (İkinci Mebhas: iki yol; veçheler: şerde nihayetsiz hayırda cüz'î, hakîki terakkî (çekirdek, kapısı şenlik saraylar), helâl dairedeki zevk (tünelde şimendifer), zaafta kuvvet (nazdar çocuk; tavuk ve arslan yavrusu, ipek ve bal dayanak)) | `ayet.bakara.257`, `ayet.mumin.60` (yeni) | — (Fâtiha 5, Nur 35, Hûd 56, Furkan 77 geçerken) | `risale.alem-sarayi` (Üçüncü Nükte'nin cihâzât kısmı) | `tat-alma` (Üçüncü Nükte) | Furkan 70, En'âm 95, Kasas 78, Âl-i İmrân 173, Tâhâ 25 |
| Yirmidördüncü Söz | `risale.esmanin-daireleri` (Birinci Dal: her âlemde bir isim hâkim; temsiller: sultanın ünvanları, hem hoca hem zâbit adam; zelzele, deniz, yavrular, gök, yer, hayvanlar, bahar ve kedilerin söylediği isimler dayanak); `risale.hakikate-uc-tarik` (İkinci Dal: Zühre, Katre, Reşha; gece adamı; Güneş, ışığın renkleri, Ay, Güneş'in aksi örnek); `risale.hadislerin-asillari` (Üçüncü Dal: hadislere dair on iki asıl; veçheler: mühimler kesrette saklı (ecel), harflerin sevabı sünbüllenir (mısır tarlası), ebedî âlem dünya ölçüsüyle tartılmaz (bedevî ve padişah, deniz ve damla), iki nazar (Yerkürenin hareketi)); `risale.kainatin-ibadeti` (Dördüncü Dal: her şey secde eder; dört nevi amele; veçheler: melekler, hayvanlar (bülbül, arı, karınca), bitkiler ve cansızlar (tohumların yayılması, yeni olgu)); `risale.ubudiyet-hayt-i-vuslat` (Beşinci Dal: ubûdiyet kavuşma ipi; tohum olacak meyve; veçheler: muhabbetin sahibi (annenin şefkati, ateşböceği, yeni olgu), ubûdiyet geçmiş nimetin neticesi (beş kuruşluk hediye, kavun tohumu), kalbin büyük lambası (iki saray)); `hadis.muskil-rivayetler` (yeni hadis tema kartı: Deccâl'in günleri, Ye'cüc ve Me'cüc (çekirge sürüleri, yeni olgu), sûrelerin sevabı, Mûsâ ve Hârûn'un sevabı) | `ayet.taha.8`, `ayet.hac.18`, `ayet.kamer.1`, `ayet.nas.1-3`, `ayet.fatiha.5` (yeni) | — | `risale.mucizat-i-enbiya` (Birinci Asıl), `risale.recm-i-seyatin` (Onikinci Asıl) | — | İhlâs 1, Mülk 26, Necm 17, Ra'd 16, Nahl 60, Âl-i İmrân 31, Yûnus 58, A'râf 158 ve 179, En'âm 76 |
| Yirmibeşinci Söz (İhtar, Mukaddime, Birinci Şu'le › Birinci Şuâ) | `risale.belagat-i-kuraniye` (belâgat-ı Kur'âniye i'câz derecesinde; beş vasıf parça; veçheler: muâraza muhâldi, manadaki belâgat (yıldızlar), üslubun bedâati (iki daire ve "Ateş kes!" temsilleri; dağlar, Güneş lamba, gece-gündüz, Ay), lafzın fesahati (ekmek ve meyve), beyanın berâati (ordu ve tabur; baharda canlanma); temsil: dağın mağarası ve sineğin kulağı) | `ayet.isra.88`, `ayet.bakara.23`, `ayet.enbiya.46`, `ayet.bakara.3`, `ayet.hadid.1`, `ayet.nebe.6-16`, `ayet.insikak.1-5`, `ayet.hud.44`, `ayet.yasin.39`, `ayet.ali-imran.154`, `ayet.hucurat.12`, `ayet.yasin.1-3`, `ayet.tur.29-43`, `ayet.taha.5` (yeni); Rûm 50, Kâf 6, Yâsîn 77-83, Bakara 74, Rahmân 33-35, Mülk 5, Yâsîn 38, Nûh 16, İhlâs 1 (yeni not) | — (Bakara 1-2, Âl-i İmrân 26, İnsan 1, Gâşiye 1, Mülk 8, Hicr 94, Hûd 13 kısa ya da geçerken) | `risale.recm-i-seyatin` (İkinci Nokta), `risale.risalet-i-ahmediye` ve `risale.kuranin-ulviyeti` (Mukaddime) | — | İsrâ 44, Enbiyâ 22, Yâsîn 69 |

Not (K-051): "zevâl tazelenmedir" hakikati (Yedinci Söz'de aynaların ve sinema perdelerinin tazelenmesiyle) Risale'de
tekrar ediyor; metin onu bir olgunun işleyişine dayandırdığı yere gelince kart açılır, bu yer de o karta eklenir.


Not (Sekizinci Söz): iki kardeş temsili (kuyu, ağaç, arslan, ejderha) dünyanın, ömrün ve ölümün temsilidir; maddi dayanak
yalnız temsilin çözümündeki "bir şeyi her şey, her şeyi bir şey yapmak" hakikatidir (toprak → bitkiler, su → hayvanlar,
besin → beden). Yeni olgular: topraktan bitkilerin bitmesi, canlıların sudan yaratılması (Cevşen: "yâ men ceale mine'l-mâi
beşerâ", Hâlık, K-059 okuması), besinin bedene dönüşmesi (Cevşen'de olgunun işi anılmıyor). Gece ve gündüz yerinin ismi
paragraftan okundu (c159); danışman gözden geçirecek.

Not (Dokuzuncu Söz): namazın mânâsı (Birinci, İkinci, Üçüncü ve Beşinci Nükte) maddi dayanağı olmadığı için kart
olmadı (K-048); Dördüncü Nükte'deki saat hakikati kart oldu. Haşir hakikati ("şu gecenin sabahı ve şu kışın baharı" kadar
kesin, nukte-04/c016; baharda haşir, nukte-05/c039) Onuncu Söz'de geniş anlatılıyor: kart orada açılınca bu iki yer o
kartın yerlerine eklenecek. Yeni olgular: mevsimlerin dönmesi, insan ömrünün evreleri (Cevşen'de ikisinin de işi
anılmıyor). Rûm 17-18'in Onuncu Söz Zeyli ve Dokuzuncu Şuâ'daki açılışları oralarda ayet kartına eklenecek.

Not (Onuncu Söz): On iki Sûret temsilî hikâyedir, hakikatleri On iki Hakikat'te; kart Hakikatlerden açıldı, Sûret
hâşiyelerinden yalnız hafıza (Yedinci Sûret) ve dikenler (Altıncı Sûret) alındı. Haşir hakikatinin Dokuzuncu Söz'deki iki
yeri (nukte-04/c016, nukte-05/c039) `risale.bahar-hasri` kartına eklendi. Yedinci Söz'ün "zevâl tazelenmedir" yeri (c073)
`risale.zeval-terhistir` kartına bağlandı. Yeni olgular: hava zerreleri, hafıza, dikenler; yeni isim: Hafîz (Cevşen bab 72).
Hakikat başlıklarındaki isimler (ör. "İsm-i Hafîz ve Rakîb'in cilvesidir") cümle kimliği taşımadığı için Esmâ'ya
yazılmadı; isimler cümleden, paragraftan ya da Hakikat'in içinden okundu.

Not (K-066, İkinci–Yedinci Söz yeniden okundu): bu Sözler'in temsîlî hikâyecikleri beşerîdir; kart, temsilin
çözümünde metin bir temsil unsurunu maddi bir olguya eşlediğinde açıldı (İkinci Söz: terhisât → ölümler, ahz-ı asker
→ doğumlar; Altıncı Söz: makine ve âletler → göz ve dil, muhârebe meydânı → dönüp bozulan dünya yüzü; Yedinci Söz:
darağacı → gece-gündüzün dönmesindeki zevâl, ilâçlar → yeryüzü sofrası ve annelerin şefkati). Üçüncü ve Dördüncü
Söz'ün çözümleri maddi olguya varmıyor (hayat yolu, çanta ve silâh; çiftlik, istasyon, bilet); kart açılmadı, yalnız
kuyruklu yıldız ve yirmi dört saat kartsız yer oldu. Dördüncü Söz'deki "berk gibi" (c033) yalnız hız benzetmesi
olduğu için olgu yapılmadı. Yeni olgular: canlıların ölümü (Cevşen: "yâ men halaka'l-mevte ve'l-hayâh", Hâlık),
kuyruklu yıldız; annelerin şefkati insan annelerini de kapsayacak biçimde genişletildi.

Not (K-067, Birinci–Onuncu Söz pilotu): kart ölçütü özlü hakikat ve temsildir; olgu kartın şartı değil, bilime
köprüsüdür. Her Söz'ün özlü hakikati kartta: Üçüncü, Dördüncü ve Sekizinci Söz'ün kartları açıldı; Dokuzuncu
Söz'ün özlü hakikati (beş vaktin her biri bir inkılâb başı) zaten `risale.kainat-saati` kartında. Her Risale kartı
metnin andığı maksada bağlandı (maksadlar/maksadlar.yaml): tevhid 6, haşir 16, adâlet ile ibâdet 9 atıf; nübüvvet
henüz hiçbir kartta yok. İkinci Söz dört maksadın anış sözlerinden hiçbirini anmıyor ("îmân" bir maksat değil):
`maksad_notu`. Maksat bağlamdan okundu; hakikatin cümlesinde ya da paragrafında yoksa bölümden (Altıncı Söz Beşinci
Kâr, Yirmidokuzuncu Söz'ün Üçüncü Esâs netice paragrafı, Otuzikinci Söz Zeyli, Onbeşinci Şuâ İkinci Kudsî Kelime).

Not (Onuncu Söz'ün Zeyli): beş parça ayrı zamanlarda yazılmış (1927–1938); Birinci Parça Dokuzuncu Şuâ'nın Mukaddimesi,
İkinci Parça Otuzuncu Lem'a'nın Beşinci Nüktesinin Dördüncü Remzi ile aynı metindir (yerleri kartlarda). Her parçanın
özlü hakikati kart oldu; Birinci Parça'nın iki Noktası iki ayrı hakikat (âhiret akîdesinin hayattaki yeri; îmânın
rükünlerinin haşre şehâdeti) olduğu için iki kart. Nübüvvet maksadı ilk kez burada anıldı (rükünlerin şehâdeti ve
hayatın peygamberlere işâreti). Dördüncü Parça Yâsîn 77-83 ile Tekvîr 1 ve 10'u açıklıyor:
üç ayet kartı açıldı (K-069); Üçüncü Parça'nın suâlindeki Nahl 77 için açılan kart K-070 ile kaldırıldı, atıfta kaldı. Yeni olgular: güneş lekeleri, bir merkezden yanan elektrik lambaları (Cevşen: Münevvir),
çürüyen maddede kaynaşan canlılar (Cevşen: Hayy, Muhyî), sineklerin çoğalması. Yeni isimler (Cevşen yerleriyle,
taslak): Mürettib, Müdebbir, Mürebbî, Latîf. Elektrik, bahar ve sinekler metinde "misâl" diye anılıyor; dayanak okundu
(danışman gözden geçirecek).

Sıradaki: Yirmibeşinci Söz, Birinci Şu'le › İkinci Şuâ.
