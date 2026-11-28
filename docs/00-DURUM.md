# LiD Koçu – Durum

Son güncelleme: 28 Kasım 2026 (Code, güvenlik denetimi Aşama 1)

Bu dosyayı her oturumun başında oku, iş bitince güncelle. Kurallar: depo kökündeki CLAUDE.md.

## Şu anki durum

| Konu | Durum |
|---|---|
| Depodaki son sürüm | 1.1.4+7 (versionCode 7) – dik ekran zorunluluğu kaldırıldı, tablet uyumu |
| Play'deki durum | Kapalı test (12 Kasım 2026'dan beri, 13 Kasım'da 12 testçi). Üretim başvurusu yapıldı mı, onaylandı mı: [Tuncay'a sor] |
| Play'e yüklenmiş son sürüm | [Tuncay'a sor] (1.1.4+7 yüklendi mi?) |
| Diller | Türkçe, İngilizce, Almanca, Arapça |
| Gelir modeli | Tek seferlik Premium (`premium`, reklamsız) + AdMob: isteğe bağlı ödüllü, sınav sonu geçiş, ana sayfa banner'ı (yalnız ücretsiz kullanıcı) |
| AdMob | Gerçek kimlikler girildi (12 Kasım). Uygulamanın AdMob onayı ve mağazaya bağlanması: [Tuncay'a sor] |
| Firebase | Analytics + Remote Config var (%50 reklamsız kontrol grubu). Crashlytics yok. |
| Satın alma imza doğrulaması | Kod hazır, lisans anahtarı boş olduğu için şu an atlanıyor (`billing_ayar.dart` > `playLisansAnahtari`) |
| Sürüm etiketleri | Yok (yalnızca CI'ın "deneme-apk" etiketi var) |
| Dal koruması (main) | Kapalı |
| Depo görünürlüğü | Gizli (private), 28 Kasım 2026'da Tuncay değiştirdi (denetim bulgusu 1a) |

## Süren işler

| İş | Kim | Dal | Durum |
|---|---|---|---|
| Güvenlik denetimi (sıradaki iş #1) | Code | claude/epic-carson-d2a4r1 | Aşama 1 (inceleme) bitti, rapor Tuncay'a verildi; hangi düzeltmelerin yapılacağı için onay bekleniyor. Kodda değişiklik yok. |

## Sıradaki işler

| # | İş | Kim | Not |
|---|---|---|---|
| 1 | Code: güvenlik denetimi – Aşama 2 (onaylanan düzeltmeler) | Code | Aşama 1 raporu verildi (28 Kasım); onay bekleniyor |
| 2 | Code: yayındaki sürüm için geriye dönük sürüm etiketi | Code | Play'deki sürüm netleşince (ör. v1.1.4); yalnızca etiket, kod değişikliği yok |
| 3 | Üretim başvurusu / yayın takibi | Sohbet + Tuncay | Kapalı test 14 günü 27 Kasım civarı doldu |
| 4 | AdMob'da rakip vatandaşlık testi ve dil kursu reklamlarını engelleme | Tuncay (sohbet yönlendirir) | Banner kararının ön şartı |
| 5 | Play lisans anahtarını `billing_ayar.dart`'a girme | Code (anahtarı Tuncay verir) | Açık anahtardır, gizli değildir; imza doğrulamasını açar |
| 6 | Türkçe ve Arapça metinleri anadil konuşuruna okutma | Tuncay | README'deki yayın öncesi açık iş |
| 7 | Eski dalları temizleme kararı | Tuncay | Aşağıdaki listeye bak; silme yalnız onayla |

## Dallar (28 Kasım 2026)

| Dal | Durum |
|---|---|
| main | Asıl dal, son kayıt 21 Kasım (1.1.4) |
| lid-kocu-yeniden-kurulum | main'de olmayan 7 kayıt (7 Kasım); eski çalışma, büyük ihtimalle gereksiz |
| surum-1.1.1 | main'de olmayan 1 kayıt; aynı değişiklik main'e farklı kayıtla girmiş görünüyor |
| yedek-kod-calismasi | main'de olmayan 1 yedek kayıt (10 Kasım, "tamamlanmadı") |
| claude/design-system-extraction-qo5pjx, cokme-duzelt, gorunum, metin, reklam, surum-1.1.0, surum-1.1.3 | Tamamen main'e girmiş, silinebilir (onayla) |

Açık PR yok.

## Değişiklik günlüğü

| Tarih | Kim | Ne |
|---|---|---|
| 2026-11-28 | Tuncay | Depo gizli (private) yapıldı (denetim bulgusu 1a) |
| 2026-11-28 | Code | Güvenlik denetimi Aşama 1: inceleme yapıldı, rapor Tuncay'a verildi (ayrıntılar depo herkese açık olduğu için buraya yazılmadı) |
| 2026-11-28 | Sohbet | CLAUDE.md ve docs/00-DURUM.md oluşturuldu; Tuncay onayladı, main'e birleştirildi (PR #2) |
| 2026-11-21 | Code | 1.1.4+7: dik ekran donanım özelliği zorunlu değil |
| 2026-11-21 | Code | 1.1.3+6: gizlilik bağlantısı, satın alma imza doğrulaması, CI sertleştirme |
| 2026-11-17 | Sohbet | Gizlilik adresi stüdyo sitesine taşındı (privacy/lid-kocu) |
| 2026-11-13 | Code | 1.1.2+5: açılış çökmesi düzeltildi; CI'a emülatörde açılış testi |
| 2026-11-13 | Code | 1.1.1+4: erişilebilirlik, Klarheit teması, renk körü modu |
| 2026-11-12 | Code | 1.1.0+3: AdMob, UMP rızası, Firebase Analytics + Remote Config |
| 2026-11-12 | Tuncay | Kapalı test sürümü Google incelemesine gönderildi |
