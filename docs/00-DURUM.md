# LiD Koçu – Durum

Son güncelleme: 28 Kasım 2026 (Code, ikinci güvenlik denetimi – PR bekliyor)

Bu dosyayı her oturumun başında oku, iş bitince güncelle. Kurallar: depo kökündeki CLAUDE.md.

## Şu anki durum

| Konu | Durum |
|---|---|
| Depodaki son sürüm | main: 1.1.4+7 (versionCode 7). Güvenlik dalında 1.1.5+8 hazır, Tuncay onayı bekliyor |
| Play'deki durum | Kapalı test (12 Kasım 2026'dan beri, 13 Kasım'da 12 testçi). Üretim başvurusu yapıldı mı, onaylandı mı: [Tuncay'a sor] |
| Play'e yüklenmiş son sürüm | [Tuncay'a sor] (1.1.4+7 yüklendi mi?) |
| Diller | Türkçe, İngilizce, Almanca, Arapça |
| Gelir modeli | Tek seferlik Premium (`premium`, reklamsız) + AdMob: isteğe bağlı ödüllü, sınav sonu geçiş, ana sayfa banner'ı (yalnız ücretsiz kullanıcı) |
| AdMob | Gerçek kimlikler girildi (12 Kasım). Uygulamanın AdMob onayı ve mağazaya bağlanması: [Tuncay'a sor] |
| Firebase | Analytics + Remote Config var (%50 reklamsız kontrol grubu). Crashlytics yok. |
| Satın alma imza doğrulaması | Lisans anahtarı girildi (1.1.5+8, güvenlik dalı). main'de hâlâ boş; birleşince açılır. Dahili test kanalında satın alma denenmeli |
| Sürüm etiketleri | Yok (yalnızca eski "deneme-apk" etiketi var; CI artık bu sürümü güncellemiyor, silinmedi) |
| Dal koruması (main) | Kapalı (açılması önerildi, Tuncay yapar) |

## Süren işler

| İş | Kim | Dal | Durum |
|---|---|---|---|
| İkinci güvenlik denetimi + 1.1.5+8 | Code | claude/ecstatic-ride-gknn3s | Bitti, PR açık, Tuncay onayı bekliyor |

## Sıradaki işler

| # | İş | Kim | Not |
|---|---|---|---|
| 1 | 1.1.5+8 PR'ını incele/birleştir, dahili test kanalında dene (satın alma + yedekten geri yükleme) | Tuncay | Test adımları PR açıklamasında |
| 2 | Code: yayındaki sürüm için geriye dönük sürüm etiketi | Code | Play'deki sürüm netleşince (ör. v1.1.4); yalnızca etiket, kod değişikliği yok |
| 3 | Üretim başvurusu / yayın takibi | Sohbet + Tuncay | Kapalı test 14 günü 27 Kasım civarı doldu |
| 4 | AdMob'da rakip vatandaşlık testi ve dil kursu reklamlarını engelleme | Tuncay (sohbet yönlendirir) | Banner kararının ön şartı |
| 5 | Firebase API anahtarını Google Cloud'da kısıtla (Android uygulaması + SHA-1, yalnız Firebase API'leri); GitHub'da dal korumasını ve Dependabot uyarılarını aç | Tuncay | Güvenlik denetimi bulguları 4, 5, 7; kod değişikliği yok |
| 6 | Türkçe ve Arapça metinleri anadil konuşuruna okutma | Tuncay | README'deki yayın öncesi açık iş |
| 7 | Eski dalları temizleme kararı | Tuncay | Aşağıdaki listeye bak; silme yalnız onayla |
| 8 | Veri güvenliği formunu 1.1.5 ile karşılaştırma | Sohbet | Code'un hazır mesajı Tuncay'da |
| 9 | Firebase küçük güncellemeleri (core 5.2, analytics 13.1, remote_config 7.1) ve pointycastle 4 (büyük sürüm) | Code | Ayrı iş; Dependabot önerisi gelince test edilerek |
| 10 | Releases'teki eski "Deneme APK" sayfası (herkese açık, debug imzalı) | Tuncay | Silinmedi; silinmesi Tuncay'ın açık onayıyla. Etiket silme kural gereği yapılmaz |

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
| 2026-11-28 | Code | İkinci güvenlik denetimi, 1.1.5+8: pubspec.lock + CI kilidi, yedek kuralları daraltıldı, imza işinde temizlik, Dependabot, Deneme APK Releases'ten çıktı, lisans anahtarı girildi (dal: claude/ecstatic-ride-gknn3s, PR bekliyor) |
| 2026-11-28 | Sohbet | CLAUDE.md ve docs/00-DURUM.md oluşturuldu; Tuncay onayladı, main'e birleştirildi (PR #2) |
| 2026-11-21 | Code | 1.1.4+7: dik ekran donanım özelliği zorunlu değil |
| 2026-11-21 | Code | 1.1.3+6: gizlilik bağlantısı, satın alma imza doğrulaması, CI sertleştirme |
| 2026-11-17 | Sohbet | Gizlilik adresi stüdyo sitesine taşındı (privacy/lid-kocu) |
| 2026-11-13 | Code | 1.1.2+5: açılış çökmesi düzeltildi; CI'a emülatörde açılış testi |
| 2026-11-13 | Code | 1.1.1+4: erişilebilirlik, Klarheit teması, renk körü modu |
| 2026-11-12 | Code | 1.1.0+3: AdMob, UMP rızası, Firebase Analytics + Remote Config |
| 2026-11-12 | Tuncay | Kapalı test sürümü Google incelemesine gönderildi |
