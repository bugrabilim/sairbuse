# Duyguların Peşinde · iPhone ve Android uygulaması

Uygulama, sitenin derlenmiş hâlini içinde taşır (Capacitor). Şiirler, fotoğraflar ve sesler telefondadır;
internet gerekmez. Mac gerekmez: derleme, imzalama ve App Store Connect'e yükleme GitHub Actions'ın Mac
makinesinde yapılır.

- Paket kimliği: `tr.bumba.duygularinpesinde` · ad: Duyguların Peşinde · yalnız iPhone, dikey
- iOS projesi: `uygulama/ios/` (Xcode projesi `App/App.xcodeproj`, Capacitor eklentileri Swift Package Manager ile)
- Mağaza metinleri ve ekran görüntüleri: `uygulama/magaza/`

## Sitenin uygulamadaki farkları

`npm run uygulama` siteyi `PUBLIC_UYGULAMA=1` ile `dist-uygulama/`'ya derler, uygulamada işe yaramayan dosyaları
çıkarır (`scripts/uygulama/hazirla.mjs`) ve iOS projesine kopyalar (`cap sync ios`).

- Ziyaret sayacı (Umami) yok; uygulama veri toplamaz (App Store gizlilik etiketi: "Data Not Collected").
- E-posta listesi formu yok; alt bilgideki bağlantı sitenin listesini Safari'de açar (rıza akışı tek yerde).
- Paylaş düğmesi ve mısra kartı iOS'un kendi paylaşım ekranını açar (kart "Görüntüyü Kaydet" ile de kaydedilir).
- Menünün en altında **Günün şiiri**: açılırsa her sabah 09.00'da bir şiir bildirimi (telefonda zamanlanır,
  önümüzdeki 60 gün; o gün yazılmış şiir varsa o). Bildirime dokununca şiir açılır.
- Dış bağlantılar (fotoğraf künyeleri, Bumba rozeti) Safari'de açılır.
- Site çok sayfalı olduğu için iOS tarafında `DizinYonlendirici` var (`App/App/AppDelegate.swift`): `/siir/x/`
  adresini `siir/x/index.html` dosyasına bağlar, bulamazsa `404.html`.

**Önemli:** Uygulama şiirleri içinde taşıdığı için siteye eklenen yeni şiir, ses kaydı ya da düzeltme
uygulamaya ancak yeni bir sürümle gelir (aşağıdaki yayın iş akışını yeniden çalıştırıp App Store'a göndermek).

## Denetim

Elle başlatılan `iOS` iş akışı (`.github/workflows/ios.yml`; her çalıştırma sahibine sorulur, Standartlar "Mobil yayın") uygulamayı simülatör için derler, simülatörde açar ve
ekran görüntüsünü indirilebilir çıktı olarak bırakır (Actions → iOS → `ios-simulator-ekran`).

## İlk kurulum (bir kez, App Store hesabının sahibi yapar)

1. **Paket kimliği:** https://developer.apple.com/account/resources/identifiers → **+** → App IDs → App →
   Description "Duygularin Pesinde", Bundle ID **Explicit** `tr.bumba.duygularinpesinde` → Continue → Register.
   Ek yetenek (capability) seçmeye gerek yok.
2. **Uygulama kaydı:** https://appstoreconnect.apple.com → Uygulamalar → **+** → Yeni Uygulama: platform iOS,
   ad "Duyguların Peşinde", ana dil Türkçe, paket kimliği yukarıdaki, SKU `duygularinpesinde-ios`, erişim tam.
   (Ad başka bir uygulamada kullanılıyorsa App Store kabul etmez; o zaman "Duyguların Peşinde · Şiirler" gibi.)
3. **API anahtarı:** App Store Connect → Kullanıcılar ve Erişim → Entegrasyonlar → App Store Connect API →
   Ekip Anahtarları. Saat Tarih için oluşturulan anahtar burada da kullanılabilir (aynı ekip). Yeni anahtar
   gerekirse **+** : erişim **Admin** (bulut imzalama ve profil için). **Issuer ID** ve **Key ID**'yi not edin,
   `.p8` dosyasını indirin (yalnız bir kez indirilebilir).
4. **GitHub sırları:** https://github.com/bugrabilim/sairbuse/settings/secrets/actions → New repository secret
   (Saat Tarih'tekiyle aynı adlar ve aynı değerler):
   | Ad | Değer |
   |---|---|
   | `ASC_KEY_ID` | Key ID |
   | `ASC_ISSUER_ID` | Issuer ID |
   | `ASC_KEY_P8` | `.p8` dosyasının tamamı (BEGIN/END satırlarıyla) |

   Bu değerler kimseyle (Claude dahil) paylaşılmaz, yalnız GitHub'a girilir.

## Yayın

1. GitHub → Actions → **iOS yayın (TestFlight)** → Run workflow (dal: `main`). İş akışı uygulamayı derler,
   imzalar ve App Store Connect'e yükler (~15–20 dk). Yapı numarası iş akışının sıra numarasıdır.
   İmzalama Saat Tarih'teki gibi bulut imzalamayla: sertifika ya da `.p12` yok. Arşiv imzasız alınır,
   `xcodebuild -exportArchive -allowProvisioningUpdates` API anahtarıyla dağıtım imzasını atıp yükler
   (`ExportOptions.plist`, ekip `3J9XN2P93D`).
2. Yükleme işlenince (birkaç dakika–yarım saat) App Store Connect → TestFlight'ta görünür. iPhone'a TestFlight
   uygulamasını kurup kendinizi iç test kullanıcısı olarak ekleyin ve deneyin.
3. GitHub → Actions → **iOS mağaza bilgileri** → Run workflow: metinler (`magaza/metinler.json`; tr, en-US, en-GB),
   ekran görüntüleri, kategoriler, telif, yaş derecelendirmesi, üçüncü taraf içerik beyanı, ücretsiz fiyat, bütün
   ülkeler ve son yapı App Store Connect'e yazılır (`scripts/uygulama/magaza.py`). Elle kalanlar: Uygulama
   Gizliliği'nde "Veri toplanmıyor" (API yok) ve App Review Information'da iletişim kişisi (ad, telefon, e-posta) ile
   not (`magaza/bilgiler.md`). Sonra sürüm sayfasında **İncelemeye Ekle → İncelemeye Gönder**.

Durum: GitHub → Actions → **iOS mağaza durumu** → Run workflow. Uygulamanın App Store kimliğini (6824072247) ve
sürümlerin durumunu yazar (`PREPARE_FOR_SUBMISSION`, `WAITING_FOR_REVIEW`, `READY_FOR_SALE` …). Sürüm 1.0
`READY_FOR_SALE` olunca `src/data/uygulama.ts` → `APP_STORE.yayinda: true` yapılır; sitede "App Store'dan indir"
bağlantısı ve iPhone Safari'deki uygulama şeridi açılır.

İnceleme: GitHub → Actions → **iOS inceleme** → Run workflow (`scripts/uygulama/inceleme.py`). `durum` gönderimin ve
öğelerinin durumunu yazar; `yeniden-gonder` reddedilen öğeyi çözüldü sayıp gönderimi yeniden incelemeye yollar. App
Review bilgi istediğinde (Guideline 2.1) cevap App Store Connect'te yazılır, ama gönderim "Unresolved Issues"ta kalır
ve "Resubmit to App Review" düğmesi kapalı durur. Arayüzdeki yolu sürüm sayfasındaki mavi **Update Review**
düğmesidir (gri ise Notes'ta bir şey değiştirip Save); bu iş akışı aynı işi API'den yapar (22 Ekim 2026'da böyle
yeniden gönderildi). Apple'a verilen tanıtım notu `magaza/metinler.json` → `inceleme_notu`.

Sonraki sürümler: `uygulama/ios/App/App.xcodeproj/project.pbxproj` içindeki `MARKETING_VERSION`'ı artırın
(1.0 → 1.1), iş akışını çalıştırın, App Store Connect'te yeni sürüm açıp yapıyı seçin.

## Android (Google Play)

Aynı site Android'de de uygulamanın içinde (`uygulama/android/`, Capacitor 8, paket kimliği `tr.bumba.duygularinpesinde`).
`npm run uygulama:android` siteyi derler ve Android projesine kopyalar; `npm run uygulama` iOS ve Android'i birlikte.

- Site çok sayfalı: `/siir/x/` adresini `siir/x/index.html`'e `MainActivity.java` → `DizinYonlendirici` bağlar
  (bulamazsa `404.html`). Capacitor uzantısız adresleri ya ana sayfaya (tek sayfa kipi) bağlar ya da hiç sunmaz;
  yönlendirici isteği Capacitor'a gitmeden önce dosya adına çevirir.
- Uygulama açıkken ekran kararmaz (`FLAG_KEEP_SCREEN_ON`), yalnız dikey; koyu tema ve koyu durum çubuğu.
- Simgeler (uyarlanabilir simge: koyu zeminde sarı damla) ve açılış görselleri `node scripts/simgeler.mjs` ile üretilir.
- Günün şiiri bildirimi yaklaşık 09.00'da gelir: Google Play tam saatli alarm iznini yalnız alarm ve takvim uygulamalarına
  verdiği için o izin manifestten çıkarıldı.
- Denetim: elle başlatılan **Android** iş akışı (`.github/workflows/android.yml`; her çalıştırma sahibine sorulur) hata ayıklama APK'sını derler, emülatörde açar ve
  `scripts/uygulama/android-dene.mjs` ile ana sayfayı, şiir sayfasını, 404'ü ve ortam sesini dener. APK (`android-apk`) bir
  Android telefona kurulup denenebilir ("bilinmeyen kaynaklardan yükleme" izniyle); ekran görüntüleri `android-emulator-ekran`.

Yerelde: Android Studio ile `npx cap open android`, ya da `uygulama/android` içinde `./gradlew assembleDebug`.

### Google Play yayını

Play Console beyanları (mağaza sayfası, görseller, uygulama içeriği, Data safety, izinler, kapalı test planı):
`uygulama/magaza/PLAY_CONSOLE.md`; başvuru öncesi kontrol listesi: `uygulama/magaza/KONTROL_LISTESI.md`. Hesap Bumba'nın
ortak kişisel Google Play hesabı (geliştirici adı "Bumba Group"); ilk üretim yayınından önce 12 kişiyle 14 gün kapalı test.

1. **Yükleme anahtarı** (bir kez, sahip): `keytool -genkeypair -v -keystore yukleme.jks -alias yukleme -keyalg RSA
   -keysize 2048 -validity 10000`. Dosya ve şifreler sahipte saklanır; Play App Signing açık olduğu için asıl imza
   anahtarını Google tutar, yükleme anahtarı kaybolursa Google'dan sıfırlanır.
2. **GitHub sırları** (yalnız sahip girer): `ANDROID_UPLOAD_KEYSTORE_B64` (`base64 -w0 yukleme.jks` çıktısı),
   `ANDROID_UPLOAD_KEYSTORE_PASSWORD`, `ANDROID_UPLOAD_KEY_ALIAS`, `ANDROID_UPLOAD_KEY_PASSWORD`.
3. **AAB:** GitHub → Actions → **Android yayın (AAB)** → Run workflow (her çalıştırma sahibine sorulur; Linux, ~10 dk).
   `bundleRelease` yükleme anahtarıyla imzalar; `android-aab` çıktısı Play Console'a elle yüklenir. Anahtar dosyası iş
   sonunda silinir.
4. Yeni sürümde `versionCode` bir artırılır, `versionName` iOS'taki `MARKETING_VERSION` ile aynı tutulur.

Play görselleri `python3 scripts/uygulama/play-gorseller.py` ile `uygulama/magaza/play/`'e üretilir (App Store ekran
görüntüleri 9:16'ya kırpılır; simge ve öne çıkan görsel marka kitinden).

## Yerelde (Mac varsa)

```sh
npm ci
npm run uygulama
npx cap open ios     # Xcode açılır; bir simülatör seçip ▶
```

Simgeler ve açılış görseli `node scripts/simgeler.mjs` ile üretilir (koyu karede hüznün sarısı damla).
