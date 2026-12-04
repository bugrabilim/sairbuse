# Başvurudan önce kontrol listesi

Standartlar "Mobil yayın (iOS ve Android)" (5.48) kontrol listesinin bu uygulamadaki karşılığı. Başvurudan önce
sahibine maddeleriyle raporlanır; durum değişince güncellenir. Son gözden geçirme: 30 Kasım 2026.

## iOS (App Store; 1.0 yayında, 1.0.1 hazırlanıyor)

| Madde | Durum | Nerede |
|---|---|---|
| 2.1 Tamamlık, inceleme notu (≤4000) | Hazır | `metinler.json` → `inceleme_notu` |
| Hesap ve deneme hesabı | Gerekmez: üyelik yok | — |
| 5.1.1(v) Hesap silme | Gerekmez: hesap açılmaz | — |
| 4.8 Giriş | Gerekmez: giriş yok | — |
| 3.1.1 Ödeme | Gerekmez: ücretsiz, satın alma yok | — |
| 4.2 Asgari işlev | Hazır: paketli site, çevrimdışı; yerel bildirim, iOS paylaşım ekranı, ekran kararmaz, Safari'de dış bağlantı | `UygulamaKopru.astro`, `SceneDelegate.swift`, `AppDelegate.swift` |
| 5.1.1 App Privacy | "Data Not Collected" (elle girildi, 1.0) | `bilgiler.md` |
| İzin metinleri | Bildirim izni yalnız "Günün şiiri" açılınca; gizlilik metninde platform bölümleri | Gizlilik → "iPhone uygulamasının izinleri" |
| 2.3.6 Yaş derecelendirmesi | 1.0'da web sayfasında kaydedildi; 1.0.1'de yeni alan çıkarsa yeniden kaydedilir | `bilgiler.md` |
| Üçüncü taraf içerik | İnceleme notunda ve Hakkında → Fotoğraflar, Haklar | `metinler.json`, `Hakkinda.astro` |
| 2.3 Metin ve görseller | Ad 18, alt başlık ≤30, anahtar kelime ≤100 bayt; 6,9" ekranlar iki dilde; iPad kapalı | `metinler.json`, `ekran/` |
| Telif | "2008 Duyguların Peşinde" (sitenin telifi, 5.48) | `metinler.json` → `telif` |
| Sürüm hattı | `MARKETING_VERSION` 1.0.1 (1.0 onaylandıktan sonra artırıldı) | `project.pbxproj` |
| Uzantı kimlikleri | Gerekmez: uzantı yok | — |
| `ITSAppUsesNonExemptEncryption` | `false` | `Info.plist` |
| 1.5 Destek | Hakkında sayfası ve bilgi@bumbagroup.com | `metinler.json` → `destek` |
| Mobil derleme | Yalnız elle, her çalıştırma sahibine sorulur | `.github/workflows/ios*.yml` |

## Android (Google Play; henüz gönderilmedi)

| Madde | Durum | Nerede |
|---|---|---|
| Hesap | Ortak kişisel hesap, 1 Aralık 2026'da doğrulandı; uygulamayı sahip oluşturur | — |
| Paket adı | `tr.bumba.duygularinpesinde` | `build.gradle` |
| `targetSdk` / `compileSdk` / `minSdk` | 36 / 36 / 24 | `variables.gradle` |
| İmzalı AAB, Play App Signing | Merkezi yayın deposundan; ürün deposunda imza ve sır yok, `versionCode` `yapiNo`'dan | `build.gradle`, `mobil/derleme.json` (yazılacak) |
| Mağaza sayfası iki dilde | Hazır | `PLAY_CONSOLE.md` |
| Görseller | Hazır (simge, öne çıkan görsel, 1080 × 1920 ekranlar) | `play/`, `scripts/uygulama/play-gorseller.py` |
| Uygulama içeriği, IARC, hedef kitle | Cevaplar hazır | `PLAY_CONSOLE.md` |
| Data safety | "Veri toplanmıyor, paylaşılmıyor"; gizlilik metniyle aynı | `PLAY_CONSOLE.md`, Gizlilik |
| İzinler | Yalnız olağan izinler; tam saatli alarm çıkarıldı | `AndroidManifest.xml`, `PLAY_CONSOLE.md` |
| Asgari işlev | Paketli, çevrimdışı, yerel özellikler | `PLAY_CONSOLE.md` |
| Kapalı test | 12 kişi, 14 gün; adresler sahipten (depoya yazılmaz) | `PLAY_CONSOLE.md` |
| Mobil derleme | Yalnız elle, her çalıştırma sahibine sorulur | `android.yml`, merkezi yayın deposu |
