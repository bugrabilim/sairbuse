# Google Play Console bilgileri

Duyguların Peşinde'nin Google Play'e girecek bütün beyanları (Standartlar "Mobil yayın" → "Android ve Google Play",
5.48). Play Console'a elle girilir; metin değişince burası da güncellenir. Hesap e-postası, hesap kimliği, satıcı
bilgisi, test kullanıcılarının adresleri ve anahtarlar buraya yazılmaz.

## Uygulama

| Alan | Değer |
|---|---|
| Hesap | Bumba'nın ortak Google Play hesabı (kişisel hesap, geliştirici adı "Bumba Group") |
| Uygulama adı | Duyguların Peşinde (İngilizce mağaza sayfasında: In Pursuit of Emotions; sahibinin kararı, 4 Aralık 2026) |
| Paket adı | `tr.bumba.duygularinpesinde` (gönderildikten sonra değişmez) |
| Varsayılan dil | Türkçe (tr-TR); ek dil İngilizce (en-GB) |
| Uygulama mı oyun mu | Uygulama |
| Ücretli mi | Ücretsiz; uygulama içi satın alma yok |
| Kategori | Kitaplar ve Referans (Books & Reference) |
| İletişim e-postası | bilgi@bumbagroup.com |
| Web sitesi | https://duygularinpesinde.bumba.tr/ |
| Gizlilik politikası | https://duygularinpesinde.bumba.tr/gizlilik/ (İngilizce: /en/privacy/; iPhone ve Android izinleri ayrı bölümlerde) |
| Sürüm | `versionName` 1.0.1, `versionCode` 2 (`uygulama/android/app/build.gradle`; iOS'la aynı sürüm numarası) |
| SDK | `minSdk` 24, `compileSdk` 36, `targetSdk` 36 (`uygulama/android/variables.gradle`) |
| Yayın biçimi | İmzalı AAB, merkezi yayın deposundan (`bugrabilim/mobil-yayin`, "Android (Play)"; Standartlar 5.52), Play App Signing açık |

## Mağaza sayfası (Store listing)

Ad en çok 30, kısa açıklama en çok 80, tam açıklama en çok 4000 karakter.

**Türkçe**
- Ad: Duyguların Peşinde
- Kısa açıklama (80): İstanbul'da yazılmış 30 şiir: bir duygunun, bir yerin, bir tarihin peşine düşün.
- Tam açıklama: `metinler.json` → `diller.tr.aciklama` (App Store'daki açıklamanın aynısı; 1209 karakter).

**English (UK)**
- Title: In Pursuit of Emotions
- Short description (67): 30 poems written in Istanbul. Follow an emotion, a place or a date.
- Full description: `metinler.json` → `diller.en.aciklama` (same as the App Store; 1445 characters).

"Yenilikler" (What's new, en çok 500): ilk Play sürümü için "İlk sürüm." / "First release."

## Görseller

`python3 scripts/uygulama/play-gorseller.py` üretir, `play/` klasöründe:

| Görsel | Dosya | Ölçü |
|---|---|---|
| Uygulama simgesi | `simge-512.png` | 512 × 512, saydamlıksız (marka kitindeki simge) |
| Öne çıkan görsel | `one-cikan-tr.png`, `one-cikan-en.png` | 1024 × 500 (paylaşım görselinden) |
| Telefon ekran görüntüleri | `tr-1…5-*.jpg`, `en-1…5-*.jpg` | 1080 × 1920 (9:16): ana sayfa, şiir, duygu, harita, zaman |

Play, uzun kenarın kısa kenarın iki katını geçmesine izin vermez; App Store görüntüleri (1290 × 2796) bu yüzden üstten
9:16 kırpılır. Tablet görüntüsü yok: uygulama yalnız telefon, dikey. Tanıtım videosu yok.

## Uygulama içeriği (App content)

| Bölüm | Cevap |
|---|---|
| Gizlilik politikası | https://duygularinpesinde.bumba.tr/gizlilik/ |
| Reklamlar | Uygulamada reklam yok |
| Uygulama erişimi | Bütün işlevler özel erişim olmadan kullanılabilir (üyelik ve giriş yok) |
| İçerik derecelendirmesi (IARC) | Kategori "Referans, haber ya da eğitim" (kitap uygulaması). Şiddet, cinsellik, küfür, kumar, uyuşturucu: yok. Kullanıcı etkileşimi, içerik paylaşımı (kullanıcılar arası), konum paylaşımı, dijital satın alma: yok. Şiirlerin üçünde ölüm ve kendine zarar imgesi var (yalnız metinde, şiirsel, açık anlatım yok); anket bunu sorarsa "hafif, seyrek" |
| Hedef kitle | 13 yaş ve üstü (13–15, 16–17, 18+). Çocuklara yönelik değil; çocukları çekecek öğe yok |
| Haber uygulaması | Hayır |
| Sağlık uygulaması | Hayır |
| Devlet uygulaması | Hayır |
| Finans özellikleri | Yok |
| COVID-19 izleme | Hayır |
| Hesap silme | Uygulamada hesap açılmaz; soru "hesap oluşturulabiliyor mu" diye gelir: Hayır |
| Data safety | Aşağıda |

## Data safety (Veri güvenliği)

- Uygulama gerekli kullanıcı verisi türlerinden herhangi birini topluyor ya da paylaşıyor mu? **Hayır.**
  - Ziyaret sayacı (Umami), reklam, analiz, çökme raporu, giriş ya da ödeme SDK'sı yok (uygulama kipinde Umami ve
    çerez bandı derlenmez: `PUBLIC_UYGULAMA=1`).
  - Tercihler (tema, dil, ses düzeyi) ve kazanım rozetleri yalnız telefonda (`localStorage`); sunucuya gitmez.
    Google'ın tanımında cihazdan çıkmayan veri "toplama" sayılmaz.
  - "Günün şiiri" bildirimi telefonda zamanlanır (`@capacitor/local-notifications`), push ya da sunucu yok.
  - E-posta listesine katılma uygulamada değil: bağlantı siteyi tarayıcıda açar; adres orada, sitenin gizlilik
    metnine göre işlenir.
  - Dış bağlantılar (fotoğraf künyeleri, Bumba Group) tarayıcıda açılır; uygulama o sayfalara veri göndermez.
- Böylece "Veri toplanmıyor" ve "Veri paylaşılmıyor"; aktarımda şifreleme ve silme talebi soruları sorulmaz.
- Gizlilik metniyle aynıdır: Gizlilik → "Telefon uygulaması", "Android uygulamasının izinleri".

## İzinler

Birleştirilmiş manifestteki izinler; hepsi olağan (normal ya da çalışma anında istenen), beyan formu gerektirmez:

| İzin | Nereden | Neden |
|---|---|---|
| `INTERNET` | Uygulama | Dış bağlantılar; içerik internetsiz çalışır |
| `POST_NOTIFICATIONS` | Yerel bildirim eklentisi | Günün şiiri (Android 13+); yalnız menüden açılınca istenir |
| `RECEIVE_BOOT_COMPLETED` | Yerel bildirim eklentisi | Telefon yeniden başlayınca bildirimleri yeniden planlamak |
| `WAKE_LOCK` | Yerel bildirim eklentisi | Bildirimin zamanında gelmesi |

Çıkarılan: `SCHEDULE_EXACT_ALARM` (tam saatli alarm Play'de yalnız alarm ve takvim uygulamalarına; manifestte
`tools:node="remove"`). Ön plan hizmeti, konum, kamera, mikrofon, rehber, depolama, tam ekran bildirim yok.

## Asgari işlev (iOS 4.2'nin Android karşılığı)

Site uygulamanın içinde paketli, internetsiz çalışır (uzak site gösterilmez). Yerel özellikler: Günün şiiri yerel
bildirimi (dokununca şiir açılır), Android paylaşım ekranı (şiir ve mısra kartı görseli), uygulama açıkken ekranın
kararmaması (`FLAG_KEEP_SCREEN_ON`), dış bağlantıların tarayıcıda açılması, çok sayfalı site için yerel yönlendirici
(`MainActivity.java` → `DizinYonlendirici`).

## Kapalı test ve ilk yayın

Kişisel hesap kuralı: üretime çıkmadan önce kapalı testte en az 12 test kullanıcısı, 14 gün kesintisiz. İlk üretim
yayınına kadar en az 3 hafta hesaplanır.

1. Hesap doğrulandı (1 Aralık 2026); uygulamayı sahip oluşturur: paket adı, ad, varsayılan dil Türkçe, ücretsiz.
2. Uygulama oluşturulur (yukarıdaki tablo), mağaza sayfası, görseller ve uygulama içeriği doldurulur.
3. Ürün deposuna derleme tarifi (`mobil/derleme.json`) yazılır; imza anahtarı ve Play sırları yalnız merkezi yayın
   deposundadır, ürün deposuna konmaz.
4. Merkezi yayın deposunun "Android (Play)" iş akışı hedef `yalniz-dosya` ile çalıştırılır (her çalıştırma sahibine
   sorulur; Linux), imzalı AAB indirilir.
5. Kapalı test kanalı açılır, AAB elle yüklenir (ilk yüklemede Play App Signing onaylanır), test kullanıcılarının
   Google adresleri bir listeye girilir (adresler depoya yazılmaz), geri bildirim adresi bilgi@bumbagroup.com.
6. 14 gün kesintisiz test; sonra "Üretime erişim" başvurusu (Play'in test sorularına cevaplar: kaç kişi denedi, ne
   değişti).
7. Üretim yayını: sahibinin onayıyla.

## İnceleme notu

İnceleme notu App Store'dakiyle aynı içerik (`metinler.json` → `inceleme_notu`); Play'de "Uygulama erişimi"
bölümüne gerek olmadığı için ayrıca girilmez. Sorulursa bu metin kullanılır.
