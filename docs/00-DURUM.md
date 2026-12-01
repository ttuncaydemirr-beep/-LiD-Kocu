# LiD Koçu – Durum

Son güncelleme: 1 Aralık 2026 (Code, 1.1.8+11 destek e-postası – PR açık, Tuncay onayı bekliyor)

Bu dosyayı her oturumun başında oku, iş bitince güncelle. Kurallar: depo kökündeki CLAUDE.md.

## Şu anki durum

| Konu | Durum |
|---|---|
| Depodaki son sürüm | main: 1.1.7+10 (versionCode 10). destek-eposta dalında 1.1.8+11 hazır (destek e-postası destek@demirgamesstudio.com), Tuncay onayı bekliyor. Play'e henüz yüklenmedi |
| Play'deki durum | Kapalı test (12 Kasım 2026'dan beri, 13 Kasım'da 12 testçi). Üretim başvurusu yapıldı mı, onaylandı mı: [Tuncay'a sor] |
| Play'e yüklenmiş son sürüm | 1.1.5+8: kapalı test kanalı, 28 Kasım'da Google incelemesine gönderildi. Önceki yüklenen sürüm: [Tuncay'a sor] |
| Diller | Türkçe, İngilizce, Almanca, Arapça |
| Gelir modeli | Tek seferlik Premium (`premium`, reklamsız) + AdMob: isteğe bağlı ödüllü, sınav sonu geçiş, ana sayfa banner'ı (yalnız ücretsiz kullanıcı) |
| AdMob | Gerçek kimlikler girildi (12 Kasım). Uygulamanın AdMob onayı ve mağazaya bağlanması: [Tuncay'a sor] |
| Firebase | Analytics + Remote Config var (%50 reklamsız kontrol grubu). Crashlytics yok. |
| Satın alma imza doğrulaması | Açık (1.1.5+8, lisans anahtarı girildi). Dahili test kanalında satın alma denenmeli |
| Sürüm etiketleri | Yok (yalnızca eski "deneme-apk" etiketi var; CI artık bu sürümü güncellemiyor, silinmedi) |
| Dal koruması (main) | Kapalı (açılması önerildi, Tuncay yapar) |

## Süren işler

| İş | Kim | Dal | Durum |
|---|---|---|---|
| 1.1.8+11: destek e-postası destek@demirgamesstudio.com | Code | destek-eposta | Bitti, PR açık, Tuncay onayı bekliyor |

## Sıradaki işler

| # | İş | Kim | Not |
|---|---|---|---|
| 1 | 1.1.5+8 kapalı test onaylanınca: satın alma ve yedekten geri yüklemeyi dene | Tuncay | Test adımları PR #3 açıklamasında; satın alma açılmazsa üretime/kademeli yayına geçme |
| 2 | Code: v1.1.5 sürüm etiketi | Code | 1.1.5+8 kapalı testte onaylanınca (main f8d56f6); yalnızca etiket |
| 3 | Üretim başvurusu / yayın takibi | Sohbet + Tuncay | 29 Kasım: Play Console'da kapalı test şartları tamam, "Üretime başvur" açık |
| 4 | AdMob'da rakip vatandaşlık testi ve dil kursu reklamlarını engelleme | Tuncay (sohbet yönlendirir) | Banner kararının ön şartı |
| 5 | Firebase API anahtarını Google Cloud'da kısıtla (Android uygulaması + SHA-1, yalnız Firebase API'leri); GitHub'da dal korumasını ve Dependabot uyarılarını aç | Tuncay | Güvenlik denetimi bulguları 4, 5, 7; kod değişikliği yok |
| 6 | Türkçe ve Arapça metinleri anadil konuşuruna okutma | Tuncay | README'deki yayın öncesi açık iş |
| 7 | Eski dalları temizleme kararı | Tuncay | Aşağıdaki listeye bak; silme yalnız onayla |
| 8 | Veri güvenliği formunu 1.1.5 ile karşılaştırma | Sohbet | Code'un hazır mesajı Tuncay'da |
| 9 | Firebase küçük güncellemeleri (core 5.2, analytics 13.1, remote_config 7.1) ve pointycastle 4 (büyük sürüm) | Code | Ayrı iş; Dependabot önerisi gelince test edilerek |
| 10 | Releases'teki eski "Deneme APK" sayfası (herkese açık, debug imzalı) | Tuncay | Silinmedi; silinmesi Tuncay'ın açık onayıyla. Etiket silme kural gereği yapılmaz |
| 11 | Mağaza görselleri (16 adet) ve stüdyo sitesi kartı yeni renkle yenilenecek | Sohbet | 1.1.6 Orkide; yeni Play simgesi tasarim/lid-kocu-simge-512.png |
| 12 | Renk körü temasındaki amber/turuncu "yanlış" rengi | Sohbet → Code | Karar verildi: Kiremit (Tuncay onayı, A). Uygulandı: cvd-dark yanlis #ff8f66, yanlisZemin #4d2418; cvd-light değişmedi (1.1.7+10, cvd-kiremit) |
| 13 | 1.1.7+10 Play AAB'sini (Actions > Derle > PR #10 birleşmesi > Artifacts > lid-kocu-play-aab) kapalı teste yükle; PR #3, #9 ve #10'daki telefon adımlarını dene | Tuncay | 1.1.5 incelemesi bittikten sonra. 1.1.6 ayrıca yüklenmez (1.1.7 içinde) |
| 14 | Play Console mağaza kaydı: 4 dilde tam açıklamadaki iletişim satırı ve Mağaza ayarlarındaki iletişim e-postası yeni adrese (destek@demirgamesstudio.com) çevrilecek | Tuncay, Sohbet adım adım | Metinler docs/magaza-kaydi.md'de güncel (1.1.8) |

## Dallar (28 Kasım 2026)

| Dal | Durum |
|---|---|
| main | Asıl dal, son kayıt 21 Kasım (1.1.4) |
| lid-kocu-yeniden-kurulum | main'de olmayan 7 kayıt (7 Kasım); eski çalışma, büyük ihtimalle gereksiz |
| surum-1.1.1 | main'de olmayan 1 kayıt; aynı değişiklik main'e farklı kayıtla girmiş görünüyor |
| yedek-kod-calismasi | main'de olmayan 1 yedek kayıt (10 Kasım, "tamamlanmadı") |
| docs/kurulum, claude/design-system-extraction-qo5pjx, cokme-duzelt, gorunum, metin, reklam, surum-1.1.0, surum-1.1.3 | Tamamen main'e girmiş, silinebilir (onayla) |

Açık PR yok.

## Değişiklik günlüğü

| Tarih | Kim | Ne |
|---|---|---|
| 2026-12-01 | Code | 1.1.8+11 (destek-eposta): destek e-postası destek@demirgamesstudio.com (uygulama, web önizleme, CLAUDE.md, README, docs); ekran görüntüsü docs/ekran/1.1.8; PR açık |
| 2026-11-30 | Code | PR #10 (1.1.7+10 Kiremit) Tuncay'ın talimatıyla main'e birleştirildi |
| 2026-11-29 | Code | 1.1.7+10 (cvd-kiremit): renk körü koyu temada yanlis #ffae5e → #ff8f66, yanlisZemin #4a2a0e → #4d2418; ekran görüntüleri docs/ekran/1.1.7; PR #10 |
| 2026-11-29 | Code | PR #9 (1.1.6+9 Orkide) Tuncay'ın talimatıyla main'e birleştirildi |
| 2026-11-29 | Code | 1.1.6+9 (renk-orkide): işaret rengi #d9a9f0, simge yenilendi (+ Play 512 PNG, tasarim/simge-uret.js), düğme yazıları Cairo, ekran görüntüleri docs/ekran/1.1.6; PR açık |
| 2026-11-29 | Sohbet | CLAUDE.md: orkide, Görsel Kimlik 6. madde, simge istisnası (renk-orkide dalında) |
| 2026-11-28 | Tuncay | 1.1.5+8 AAB kapalı test kanalına yüklendi, incelemeye gönderildi |
| 2026-11-28 | Code | İkinci güvenlik denetimi, 1.1.5+8: pubspec.lock + CI kilidi, yedek kuralları daraltıldı, imza işinde temizlik, Dependabot, Deneme APK Releases'ten çıktı, lisans anahtarı girildi (PR #3, Tuncay onayıyla main'e birleşti) |
| 2026-11-28 | Sohbet | CLAUDE.md ve docs/00-DURUM.md oluşturuldu; Tuncay onayladı, main'e birleştirildi (PR #2) |
| 2026-11-21 | Code | 1.1.4+7: dik ekran donanım özelliği zorunlu değil |
| 2026-11-21 | Code | 1.1.3+6: gizlilik bağlantısı, satın alma imza doğrulaması, CI sertleştirme |
| 2026-11-17 | Sohbet | Gizlilik adresi stüdyo sitesine taşındı (privacy/lid-kocu) |
| 2026-11-13 | Code | 1.1.2+5: açılış çökmesi düzeltildi; CI'a emülatörde açılış testi |
| 2026-11-13 | Code | 1.1.1+4: erişilebilirlik, Klarheit teması, renk körü modu |
| 2026-11-12 | Code | 1.1.0+3: AdMob, UMP rızası, Firebase Analytics + Remote Config |
| 2026-11-12 | Tuncay | Kapalı test sürümü Google incelemesine gönderildi |
