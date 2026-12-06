# Nizam Atlası

Bilimsel yasalar, Kur'an'da dikkat çekilen hakikatler, peygamber mucizeleri ve Risale-i Nur'daki kanunlardan oluşan dört alanı, **her birini kendi doğrulama ölçütüyle** derleyip **türü belli bağlantılarla** birbirine bağlayan bir katalog.

Kurulum için: **[KURULUM.md](KURULUM.md)** (kendi bilgisayarınız, GitHub ve sunucu).

## Çerçeve: iki kitap

Kâinat ve Kur'an aynı Zât'ın eserleridir: kâinat kudretinin, Kur'an kelâmının eseri. Biri diğerini tefsir eder; ikisi uyum içindedir. Bilimin keşfettiği yasalar, "şeriat-ı fıtriye"nin (tekvinî şeriat) maddeleridir.

Dört alan bu çerçeveye şöyle yerleşir:

| Alan | Çerçevedeki yeri |
|---|---|
| Bilimsel yasalar | Şeriat-ı fıtriyenin bilimce keşfedilmiş maddeleri |
| Kur'anî hakikatler | Kelâm; kâinata bakmaya davet eder |
| Mucizeler | Hârik-ı âdet: yasanın alışılmış işleyişinin aşılması; her biri bir teknoloji ufku |
| Risale kanunları | İkisi arasında köprü: fiziksel temsillerle hakikati anlatır |

**Mucizelerde esas kaynaklar:** Kur'an, 19. Mektup (Mucizat-ı Ahmediye) ve 20. Söz'ün İkinci Makamı.

## Hızlı başlangıç

Günlük çalışma kendi bilgisayarınızda yapılır; sunucu yalnızca ağır işler içindir (bkz. KURULUM.md).

Slaytları yalnızca görmek için hiçbir şey kurmanız gerekmez: GitHub her birleştirmeden sonra onları kendisi derler. Depoda **Actions → Slaytlar** → son çalıştırma → **Artifacts** bölümünden **slaytlar** dosyasını indirip **slaytlar.html**'i açın.

Yerelde üretmek için:

```powershell
conda activate nizam
python araclar\dogrula.py                 # kartları ve bağlantıları denetle
python araclar\slayt_uret.py              # ciktilar\slaytlar.qmd üret
python araclar\slayt_uret.py --mana       # tefekkür katmanını da göster
quarto render ciktilar\slaytlar.qmd       # HTML (asıl tasarım) + PowerPoint (düzenlenebilir taslak)
```

## Klasörler

| Klasör | İçerik |
|---|---|
| `sema/` | Dört kart türünün şemaları, bağlantı şeması ve bağlantı türleri |
| `kartlar/yasa`, `ayet`, `mucize`, `risale` | Her kart ayrı bir YAML dosyası |
| `baglantilar/` | Kartlar arası bağlantılar (ilişkiler kartlarda değil, burada tutulur): `yasalar.yaml` yasa-yasa, `pilot-mr.yaml` alanlar arası |
| `kaynaklar/kaynakca.bib` | Ortak kaynakça (Zotero + Better BibTeX ile dışa aktarım) |
| `sablonlar/` | Yeni kart şablonları ve slayt stili |
| `araclar/` | Doğrulama ve slayt üretim betikleri |
| `gorseller/` | Şemalar, çizimler, Manim sahneleri |
| `notlar/` | Karar günlüğü ve toplantı notları |
| `ciktilar/` | Üretilen dosyalar (git'e girmez) |

Ayet kartlarının Arapça metni depodaki `kaynaklar\kuran-metni.yaml` dosyasındadır (quran.ai'dan, K-017). Ham veri (Tanzil, Quranic Arabic Corpus, PDF'ler) ise **depoya girmez**:

- **Kendi bilgisayarınızda** ham veri gerekmez. Tanzil metni yalnız `ayet_tara.py` ile tarama yapacaksanız gerekir: `veri\tanzil\quran-uthmani.txt` (git'e girmez).
- **Sunucuda** bütün ham veri `D:\nizam\veri` altında durur ve `NIZAM_VERI` ortam değişkeniyle bulunur.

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
- Ayet kartı, en az iki tefsir notu dolmadan incelemeye gönderilemez.
- Risale kartı, orijinal ifade ve baskı bilgisi olmadan onaylanamaz.
- Risale alıntıları Risale-i Nur eklentisiyle bulunur; her alıntının cümle kimliği `metin_id` alanına yazılır (ör. `sozler/29/.../c011`). Onaylı kartta ve hakem onayı almış Risale bağlantısında zorunludur (K-016).
- Arapça metin kartlara elle yazılmaz; Claude quran.ai bağlayıcısından alıp `kaynaklar/kuran-metni.yaml` dosyasına olduğu gibi aktarır, slaytlar oradan çeker (K-017).
- Mucize kartı Kur'an, 19. Mektup veya 20. Söz İkinci Makam'dan en az birine dayanır.
- Her mucize kartının bir **teknoloji ufku** (`ufuk`) vardır. Ufkun dayanağı yazılır: Risale ufku kendisi kuruyorsa `kaynak_metin` (onay için kısa alıntı zorunlu), ilke ekip tarafından bu mucizeye uygulanıyorsa `ekip_yorumu`. Slaytlarda bu etiket görünür.

**Bağlantılar**

- Her bağlantıda `kuran` alanı ilişkiyi kimin kurduğunu söyler: `kaynak_metin`, `klasik_tefsir` veya `ekip_yorumu`. Slaytlarda bu etiket görünür.
- `ispatlar` ve `onceden_haber_verir` türleri **bilerek dışlanmıştır** (gerekçe: `sema/baglanti_turleri.yaml`).
- Yasa ile yasa dışı bir kart arasındaki bağlantı, biri `bilim`, biri `ilahiyat` veya `risale` alanından **iki hakem onayı** olmadan onaylı sayılmaz.

## Çalışma akışı

1. **Her kart bir GitHub "issue"su.** Etiketler: `yasa`, `ayet`, `mucize`, `risale`. Kilometre taşı: `Faz 1 – MR pilotu`.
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
