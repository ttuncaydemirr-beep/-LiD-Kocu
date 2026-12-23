# LiD Koçu – Durum

Son güncelleme: 22 Aralık 2026 akşam (Genel Müdür – 1.1.11+14 reklam içeriği sınırı ana dalda; kapalı teste yüklendi)

Bu dosyayı her oturumun başında oku, iş bitince güncelle. Kurallar: depo kökündeki CLAUDE.md.

## Devir notu (3 Aralık 2026, proje sohbeti)

Yeni proje sohbeti buradan devam eder. Açılış mesajı: "LiD Koçu, docs/00-DURUM.md'yi oku ve devam et."
- Açık dal / onay bekleyen birleştirme: yok (LiD PR #19 ve site PR #4, 10 Aralık'ta birleşti). Açık PR'lar yalnızca Dependabot #4–#8 (birleştirilmeyecek; 12. maddede ayrı iş).
- **Yayın sonrası devir (19 Aralık):** 1.1.9 (12) 16 Aralık'tan beri yayında, v1.1.9 etiketi konuldu, AdMob bağlandı. Kod dondurma kalktı. Önerilen sıra: (a) 13. iş AdMob kimlikleri Secrets'a (Code), (b) 1.2: geri tuşu uyarısı + tanıtım turu + 'Bizi değerlendir' (Code, %20 kademeli yayın), (c) 10. iş Dependabot. Geçici 'etiket-v1.1.9' dalı Tuncay'ca silinecek. Ölçüm: AdMob 2–4 hafta sonra, Android vitals ve yorumlar ilk haftalarda.
- Görsel önizleme sayfası (orkide ve kiremit seçenekleri): https://claude.ai/artifact/Ku7w7GSnQaHLQACzEc6xXV

## Şu anki durum

| Konu | Durum |
|---|---|
| Depodaki son sürüm | **1.1.10+13 (versionCode 13)**, 22 Aralık: izin formu çıkmayan ülkelerde (Türkiye dahil) reklam ve Analytics sinyali kişiselleştirilmez. Dal `claude/npa`, CEO "birleştir" dedi; CI yeşil (https://github.com/ttuncaydemirr-beep/-LiD-Kocu/actions/runs/50922210709), bağımsız denetim uygun, telefonda denenmeli. Play'e yüklenmedi; sırada CEO yayın onayı, ilk aşama en fazla %20. Önceki: 1.1.9+12 (versionCode 12) – Orkide (1.1.6) + renk körü Kiremit (1.1.7) + destek e-postası (1.1.8) + "BAMF ile bağlantılı değildir" notu (1.1.9) |
| Play'deki durum | **Yayında (16 Aralık 2026), 1.1.9 (12), %100** (ilk yayında kademeli açma yok). Önceki: Kapalı test. 14 Aralık'ta 2. üretim başvurusu gönderildi, inceleme bekleniyor. 29 Kasım'da üretim başvurusu yapıldı; Google 1 Aralık'ta reddetti ("test yetersiz") ve 14 gün daha kapalı test istedi. Yeni 14 gün ~1 Aralık'ta başladı, ~15 Aralık'ta dolar |
| 1.1.11 kapalı test yüklemesi | 22 Aralık akşam: `claude/reklam-siniri` ana dala alındı (80ed249, CEO "Birleştir ve yükle" 18:38, bağımsız denetim temiz). Reklam içeriği üst sınırı G. Derle #143 yeşil, 1.1.11 (14) Alpha kanalına yüklendi (#144: https://github.com/ttuncaydemirr-beep/-LiD-Kocu/actions/workflows/derle.yml), Google onayladı, testçilere açık (23 Aralık kontrolü). Telefonda denenmeli. Üretim ayrı CEO onayı ister. Yükleme adımı hâlâ `claude/play-yukleme` dalında |
| 1.1.10 kapalı test yüklemesi | 22 Aralık 11:31: 1.1.10 (13) Alpha kanalına yüklendi, Google ön kontrolünde. CEO onayıyla `play-upload` hesabına yalnız LiD Koçu için "test kanallarına yayınlama" izni verildi (üretim izni yok). Yükleme adımı `claude/play-yukleme` dalında, "birleştir" onayı bekliyor. Üretim 1.1.9 (12). Sırada: telefonda deneme, sonra üretim için ayrı onay (https://github.com/ttuncaydemirr-beep/-LiD-Kocu/actions/runs/50995869651) |
| Play'e yüklenmiş son sürüm | 1.1.9 (12): kapalı test kanalında etkin (Tuncay, 13 Aralık) |
| Testçiler | "Test Ekibimiz" listesi 34 kişi; 1 Aralık'ta her birine ayrı test ricası e-postası gönderildi (haftada 2-3 açma, 1 deneme sınavı, "Geri bildirim gönder"). 3 Aralık'ta Tuncay ücretli test ekibi tuttu; ekip listeye eklendi ve İngilizce görev metni iletildi (3 Aralık, Tuncay doğruladı) |
| Mağaza kaydı | İletişim e-postası destek@demirgamesstudio.com; 4 dilde tam açıklamanın iletişim satırı 3 Aralık'ta değiştirildi (incelemede). Mağaza görselleri hâlâ eski sarı-mavi (kurala aykırı, 2. madde) |
| %15 hizmet ücreti | Geliştirici hesabı düzeyinde başka uygulama için yapılmıştı; LiD Koçu için de geçerli (3 Aralık, Tuncay) |
| Veri güvenliği formu | 28 Kasım'da Code'un envanteriyle karşılaştırıldı, uyumlu; değişiklik gerekmedi |
| Diller | Türkçe, İngilizce, Almanca, Arapça |
| Gelir modeli | Tek seferlik Premium (`premium`, reklamsız) + AdMob: isteğe bağlı ödüllü, sınav sonu geçiş, ana sayfa banner'ı (yalnız ücretsiz kullanıcı) |
| AdMob | Gerçek kimlikler girildi (12 Kasım). 16 Aralık: Google Play'e bağlandı, doğrulandı, onay durumu 'Hazırlanıyor'. Uygulama yükleme reklamı engeli: 'Einbürgerungstest' ve 'Leben in Deutschland' aramalarındaki tüm Google Play uygulamaları + 'Deutsch lernen'in ~%75'i; 500 engel sınırı doldu |
| Firebase | Analytics + Remote Config (%50 reklamsız kontrol grubu). Crashlytics yok. Storage/Firestore yok, ücretsiz plan. API anahtarı kısıtlı |
| Satın alma imza doğrulaması | 1.1.5'ten beri kodda; 6 Aralık'ta 1.1.8 ile telefonda test kartıyla denendi, çalışıyor |
| Sürüm etiketleri | v1.1.9 → `d646311` konuldu (16.12.2026, Tuncay GitHub sitesinden yayın sayfasıyla; Code doğruladı: etiket `d6463113f9bda23b61162c74bffc7a5de3398ab6` kaydında, Play'deki AAB bu kayıttan derlendi, Actions 48409859881). Code oturumu etiket yazamıyor; sonraki etiketler de aynı yolla konur: kayda geçici dal aç → yayın sayfasında o dalı hedef seç → dalı sil |
| Dal koruması (main) | Açık (ruleset "main-koruma": silme ve force push engelli). Yalnızca DURUM.md doğrudan main'e gidebilir |

## Süren işler

| İş | Kim | Dal | Durum |
|---|---|---|---|
| 1.1.9+12: "bağlantılı değildir" notu ve "BAMF'ın resmî sitesi (dış bağlantı)" | Tuncay | – | Main'e birleşti (PR #17, Tuncay onayı). İmzalı AAB hazır (Actions çalışması 48409859881, LiD-Kocu-1.1.9-12.aab). Sırada: Tuncay kapalı teste yükler, sonra telefonda 4 adımlı deneme |

## Sıradaki işler (öncelik sırasıyla)

| # | İş | Kim | Büyüklük | Not |
|---|---|---|---|---|
| 2 | Mağaza görselleri: 4 dilde 3'er ekran görüntüsü + 1'er özellik grafiği (16), 512 px simge (tasarim/lid-kocu-simge-512.png) ve stüdyo sitesi kartı yeni renklerle | Sohbet (ekip) | Orta-büyük | 16 görsel hazır ve bağımsız denetimden geçti (dal sohbet/magaza-gorselleri, tasarim/magaza/play). de/ar yeniden çekildi; LiD PR #12 ve site PR #2 ana dala birleştirildi (5 Aralık), site yayında. tr/en de yeniden çekildi, 16 görsel kesin (PR #13, site PR #3 birleştirildi). Tuncay 5 Aralık'ta 4 dilde Play Console'a yükledi (orkide simge dahil) ve incelemeye gönderdi. 16 görsel + 4. ekran (4 dil, PR #14) Play Console'a yüklendi, incelemede (5 Aralık). Kalan: yalnızca Google onayı |
| 4 | P0 – Kapalı test şartı: Play Console'da en az 12 testçinin 14 gün kesintisiz katıldığını doğrulamak (7. gün kontrolü yapılmadı) | Tuncay (ekran görüntüsü) + Sohbet | Küçük | Ekranlar: Kapalı test - Alpha > Test kullanıcıları; Kalite > Kapalı test geri bildirimi. Gerekirse kişiye özel hatırlatma e-postası, toplu e-posta yok |
| 6 | P0 – Üretim başvurusu (~15 Aralık, test şartı doğrulanınca): form gerçek verilerle, dürüst ve özgün yazılır. Testers Community'nin hazır cevapları olduğu gibi kullanılmaz (yapılmamış değişiklikleri ve yapılmamış anketi yapılmış gösteriyor, DE'yi atlıyor). Ücretli hizmet açıkça yazılır; testçilerin kullandığı özellikler, ilk retten sonra neyin değiştiği, gerçek değişiklikler (1.1.5–1.1.9) ve kendi 6/6 telefon denememiz yazılır; yıllık indirme beklentisi 1.000–10.000. Başvuru öncesi son uyum kontrolü | Sohbet taslak → ChatGPT GM ile ortak gözden geçirme → CEO onayı → Tuncay gönderir | Orta, kritik | Raporlar: Testers Community geri bildirim + üretim formu (13 Aralık, sohbette) |
| 14 | P1 – ASO: mağaza açıklamaları 4 dilde arama kelimeleriyle, her dilde doğal (kelime listesi ChatGPT GM'den; yıllı ifade yalnız katalog o yıl için doğrulanırsa; DE başlık önerisi "Einbürgerungstest – LiD Koçu", 30 karakter sınırı kontrol edilir) | Sohbet | Orta | Metin hazır, ChatGPT GM MUTABIK, CEO onayladı (13 Aralık): docs/magaza-aso.md ve magaza-kaydi.md 1–4. Tuncay 13 Aralık'ta Play Console'a girdi, incelemeye gönderdi. Onaylanırsa başvuru 8. cevabına eklenir; başvuruyu geciktirirse beklenmez |
| 15 | P2 – Üretim onayından sonra 1.2: geri tuşunda "çıkmak için tekrar bas" uyarısı + 2–3 ekranlık atlanabilir tanıtım turu (test raporu önerileri) | Code | Orta | Başvuruya kadar yapılmaz |
| 7 | Yayın: %20 kademeli, ardından Code sürüm etiketi | Tuncay + Code | Küçük | |
| 8 | AdMob: uygulamayı mağazaya bağlama, rakip vatandaşlık testi ve dil kursu reklamlarını engelleme | Tuncay, Sohbet adım adım | Küçük | Banner kararının ön şartı |
| 9 | Ücretli test ekibi ve yayın sonrası ilk yayın e-postası (her alıcıya ayrı) | Sohbet | Küçük | Yayın e-postası yalnız ilk yayında, sonra her 5 güncellemede bir |
| 10 | Dependabot PR'ları #4–#8 (actions; flutter-kucuk; pointycastle 4 büyük sürüm, satın alma doğrulamasını etkiler) | Code | Orta | Yayından sonra, ayrı iş olarak test edilerek |
| 11 | Türkçe ve Arapça metinleri anadil konuşuruna okutma | Tuncay | Orta | |
| 13 | Üretim onayından sonraki ilk güncelleme: gerçek AdMob kimlikleri (uygulama kimliği + banner, geçiş, ödüllü birim) `reklam_ayar.dart`'tan GitHub Secrets'a taşınır; Play AAB'si kimlikleri oradan alır | Code (+ Tuncay Secrets'a girer) | Orta | Bilinen, planlı; başvurudan sonra (stüdyo kararı, 7 Aralık). Secrets adımları iş başlarken Tuncay'a verilir. Kimlikler depo geçmişinde kalır (geçmiş silinmez); kimlikler şifre değildir |
| 12 | Eski dalları ve Releases'teki eski "Deneme APK" sayfasını temizleme | Tuncay (GitHub sitesinden) | Küçük | Tuncay 7 Aralık'ta onayladı: aşağıdaki listede "silinecek" yazan 16 dal + Deneme APK sayfası ve deneme-apk etiketi. Code oturumu silemiyor (GitHub silmeye izin vermiyor), Tuncay siteden siler |

## Dallar (7 Aralık 2026, Code kontrol etti)

| Dal | Durum |
|---|---|
| main | Asıl dal |
| gorunum, metin, reklam, surum-1.1.0, surum-1.1.3, cokme-duzelt, docs/kurulum, cvd-kiremit, renk-orkide, destek-eposta, claude/design-system-extraction-qo5pjx, claude/ecstatic-ride-gknn3s, claude/google-ads-skills, sohbet/devir-kurali, sohbet/magaza-gorselleri, sohbet/magaza-4-ekran | **Silinecek (16 dal, Tuncay onayladı).** Bütün kayıtları main'de, silinince bir şey kaybolmaz |
| claude/youthful-planck-fziqq8 | 7 Aralık Code oturumu (bu DURUM güncellemesi). Birleştirilince silinebilir |
| surum-1.1.1 | Kalıyor. main'de olmayan 1 kayıt (tema düzeltmesi; aynısı main'e başka biçimde girmiş) |
| claude/epic-carson-d2a4r1 | Kalıyor. main'de olmayan 2 eski DURUM notu (28 Kasım) |
| lid-kocu-yeniden-kurulum | Kalıyor. main'de olmayan 8 kayıt (8 Kasım, ilk kurulum çalışması) |
| yedek-kod-calismasi | Kalıyor. main'de olmayan 9 kayıt (11 Kasım, "tamamlanmadı" yedeği; eski mağaza metinleri, gizlilik taslağı) |
| dependabot/... (5 dal) | Açık PR #4–#8'e ait, dokunulmaz (10. iş) |

Releases: "Deneme APK" ön sürümü (LiD-Kocu-deneme.apk) ve deneme-apk etiketi silinecek (Tuncay onayladı).

## Değişiklik günlüğü

| Tarih | Kim | Ne |
|---|---|---|
| 2026-12-16 | Code | v1.1.9 etiketi konuldu (Tuncay, geçici `etiket-v1.1.9` dalı üzerinden GitHub yayın sayfası) ve doğrulandı: `refs/tags/v1.1.9` → `d6463113f9bda23b61162c74bffc7a5de3398ab6`. Geçici dal `etiket-v1.1.9` silinebilir (Tuncay) |
| 2026-12-16 | Code | 1.1.9 (12) yayında (Tuncay, ilk yayın %100; Play ilk üretim sürümünde kademeli açmaya izin vermez). v1.1.9 etiketi için kayıt doğrulandı: `d6463113f9bda23b61162c74bffc7a5de3398ab6` (PR #17 birleştirmesi, sürüm 1.1.9+12, AAB'yi üreten Actions çalışması 48409859881). Etiket bu oturumdan konamadı (git push ve API 403); Tuncay'a site üzerinden adımlar verildi |
| 2026-12-16 | Tuncay | AdMob: uygulama Google Play'e bağlandı (doğrulandı, onay 'Hazırlanıyor'); rakip uygulama yükleme reklamları engellendi, 500 sınırı doldu. 8. iş kapandı. Ölçüm: 2–4 hafta sonra reklam geliri düşükse 'Deutsch lernen' engelleri gözden geçirilir |
| 2026-12-16 | Tuncay | Karar: ilk yayın e-postası gönderilmeyecek (9. iş kapandı). AdMob adımları verildi: mağazaya bağlama + rakip vatandaşlık testi ve dil kursu uygulama reklamlarının engellenmesi |
| 2026-12-16 | Tuncay + Sohbet | LiD Koçu 1.1.9 (12) yayında; mağaza sayfası açılıyor (Demir Games Studio, yükle düğmesi, 'Contains ads', 'In-app purchases'). Sırada: Code v1.1.9 etiketi; AdMob mağaza bağlantısı + rakip reklam engeli (Tuncay, Sohbet adım adım); ilk yayın e-postası (her alıcıya ayrı); ilk günlerde Android vitals ve yorum takibi; sonra 13. iş (AdMob kimlikleri Secrets'a) ve 1.2 (%20 kademeli) |
| 2026-12-15 | Tuncay + Sohbet | Google üretim erişimini onayladı. İlk üretim sürümü: kapalı testteki 1.1.9 (12) kitaplıktan eklenir, 4 dilde sürüm notu. Not: Google ilk yayında kademeli açmaya izin vermiyor (yalnız güncellemelerde), bu yüzden ilk yayın %100; %20 kuralı ilk güncellemeden itibaren uygulanır. Yayından sonra: Code v1.1.9 etiketi, AdMob mağaza bağlantısı, ilk yayın e-postası (her alıcıya ayrı) |
| 2026-12-14 | Tuncay | 2. üretim başvurusu gönderildi (docs/uretim-basvurusu.md metni; 8. cevapta mağaza metni yayınlandığı için 'and texts' hali; 2: Difficult, 7: 1.000–10.000). Sırada: Google cevabı; onaylanırsa %20 kademeli yayın + Code sürüm etiketi; testçiler inceleme bitene kadar grupta kalır |
| 2026-12-14 | Tuncay + Sohbet | Kontrol paneli: 3 şartın üçü de tamam (12+ testçi, inceleme tarihinden itibaren 14 gün), "Üretime başvur" düğmesi açık. P0: gizlilik sayfası açılıyor (4 dil, AdMob/Firebase anılıyor, destek adresi doğru); SDK değişmediği için veri güvenliği formu 28 Kasım kontrolüyle uyumlu; karakterler ≤ 289. Kalan: 8. cevap seçimi (mağaza metni onayı), Tuncay formu gönderir |
| 2026-12-13 | Sohbet | Başvuru belgesi hazırlığı (dal sohbet/basvuru-hazirlik): bütün cevaplar yeniden sayıldı (hepsi ≤ 289 karakter); ASO onaylanırsa kullanılacak 8. cevap (289 karakter) ve P0 listesine 'mağaza metni onaylı mı' maddesi eklendi; eski 'CEO onayı bekliyor' satırı düzeltildi. Birleştirme onayı bekliyor |
| 2026-12-13 | Tuncay | ASO metinleri 4 dilde Play Console'a girildi, incelemeye gönderildi |
| 2026-12-13 | Sohbet + ChatGPT GM + Tuncay | ASO: 4 dilde kısa ve tam açıklama yenilendi (iki sınav ayrı, 17 yalnız geçme eşiği, gösterge garanti değil, internetsiz kapsam sınırlı, TTS açık; 15 eşiği doğrulanmadığı için yok; başlıklar aynı). ChatGPT GM küçük revizyonlarla MUTABIK, CEO onayladı, PR #25 |
| 2026-12-13 | Tuncay | Başvuru metnini onayladı, PR #23 birleştirildi (docs/uretim-basvurusu.md). Sırada: düğme açılınca (~15 Aralık) P0 kontrol listesi, sonra Tuncay formu gönderir |
| 2026-12-13 | Sohbet + ChatGPT GM | Başvuru metni revize edildi (300 karakter sınırı, harici/kendi test ayrımı, 9–10. sorular düzeltildi); ChatGPT GM nihai kararı MUTABIK. BAMF kullanım hakkı: katalog EinbTestV Anlage 1, § 5 Abs. 1 UrhG resmî eser (avukat teyidi yok). Gönderim şartları: Play Console 14 gün doğrulaması, testçiler korunur, P0 listesi, CEO onayı |
| 2026-12-13 | Tuncay + Sohbet | 1.1.9 telefonda denendi 4/4 (not metni TR/DE, BAMF dış bağlantı, Premium ve ilerleme korunuyor). Kontrol paneli: 12 testçi 12 gündür kesintisiz kayıtlı → düğme ~15 Aralık. Risk: sayı tam 12, kimse ayrılmamalı. Testçiler 2 Google Grubu ile (stüdyo + Testers Community); ülke 178. Başvuru taslağı: docs/uretim-basvurusu.md (ChatGPT GM gözden geçirmesi ve CEO onayı bekliyor) |
| 2026-12-13 | Tuncay | 1.1.9 (12) kapalı testte etkin. Sırada: telefonda kısa deneme (not metni, dış bağlantı, Premium korunuyor mu) ve testçi sayısı ekranı |
| 2026-12-13 | Sohbet + ChatGPT GM + Tuncay | Testers Community raporları değerlendirildi: çökme/hata yok; öneriler ASO, tanıtım turu, geri tuşu onayı. ChatGPT GM ile mutabakat, CEO onayladı: başvuruya kadar kod dondurma (1.1.9 hariç), form dürüst ve gerçek verilerle (hazır cevaplar kullanılmaz), ASO P1, geri tuşu + tanıtım turu 1.2'ye. Sırada: testçi sayısı ekranı ve 1.1.9 yükleme durumu |
| 2026-12-10 | Code | Tuncay onayıyla LiD PR #19 (web önizleme + docs, CI yeşil) ve site PR #4 (privacy/lid-kocu, yayın işi başarılı) birleştirildi; içerik incelendi: yalnızca onaylı cümle ve tarih değişmiş. Eski 'temsil etmez' cümlesi hiçbir yerde kalmadı |
| 2026-12-10 | Sohbet | 'Bağlantılı değildir' notu (1.1.9 onaylı cümleler, 4 dil): web önizleme (src + dist, testler geçti), docs/index.html, docs/gizlilik.html → LiD PR #19; stüdyo sitesi privacy/lid-kocu (son güncelleme 10 Aralık 2026) → site PR #4. Mağaza açıklaması zaten uygun. Birleştirme onayı bekliyor |
| 2026-12-09 | Code | Tuncay onayıyla PR #17 (1.1.9+12) main'e birleştirildi; CI yeşil (105 test, emülatörde açılış; ilk denemedeki Maven 429 hatası geçiciydi, yeniden çalıştırınca geçti). İmzalı AAB üretildi. Kapalı teste yükleme Tuncay'da |
| 2026-12-09 | Code | 1.1.9+12 (claude/resmi-degil-1.1.9): metin.json'da dis (4 dil) 'bağlantılı değildir', testCenter 'BAMF'ın resmî sitesi (dış bağlantı)' (adres aynı); yeni test resmi_degil_test.dart; README. Bağımsız denetim: kritik/önemli bulgu yok, Türkçe ek düzeltildi. PR #16 (DURUM) birleştirildi. Kalan (Sohbet): web önizleme, docs/index.html, docs/gizlilik.html ve stüdyo sitesindeki gizlilik sayfasında eski 'temsil etmez' cümlesi |
| 2026-12-09 | Tuncay | Kararlar: uygulamadaki not güçlendirilecek (1.1.9+12, ayrı dal), cümleler onaylandı; DURUM değişiklikleri PR ile main'e |
| 2026-12-09 | Code | Play ürün şartları (son tarih 15 Şubat 2027) kontrolü: R8 küçültme ve kaynak küçültme yayın derlemesinde açık. DEX boyutu ölçülemedi (oturum ağı CI paketini indiremiyor); tahmin 10 MB'nin altında, ölçülmedi. Android vitals bellek (P90): üretimde olmadığı için veri yok, yayından sonra Play Console'da bakılacak. İstenirse CI'a DEX boyutu adımı (13. işle birlikte) |
| 2026-12-09 | Code | Play yanıltıcı davranış (devlet mühürleri) kontrolü: uygulamada, simgede, 16+4 mağaza görselinde ve depodaki mağaza metinlerinde arma/kartal, BAMF veya kurum logosu yok; uygulamada resim yok (arma soruları yazılı açıklamalı). 'Resmî değildir' notu: mağaza açıklamasının ilk satırı (4 dil), özellik grafikleri (4 dil), uygulamada ilk açılış ve her sayfanın alt bilgisi. Öneri (isteğe bağlı, Tuncay'ın kararı): uygulama notuna 'bağlantılı değildir' ifadesini eklemek. Play Console'daki canlı metin Tuncay'ca gözle doğrulanmalı |
| 2026-12-07 | Code | 12. iş: dallar yeniden kontrol edildi (21 eski dal). Tuncay onayıyla 16 dal (tamamı main'de) ve Deneme APK sayfası + deneme-apk etiketi silinecek; main'de olmayan kayıt taşıyan 4 dal kalıyor. Code oturumu silemedi (GitHub silmeye izin vermiyor); silme Tuncay'a adım adım verildi |
| 2026-12-07 | Code | Tuncay onayıyla PR #15 (Google reklam skill'leri + reklam denetimi notu) ana dala birleştirildi; CI yeşil. Kararlar: gerçek AdMob kimliklerinin Secrets'a taşınması bilinen, planlı; başvurudan sonra (13. iş); banner için uygulamanın kendi kuralı geçerli, değişiklik yok |
| 2026-12-07 | Code | Google'ın 4 reklam skill'i (google/skills 7507b18, Arrowtile ile aynı, değiştirilmeden, Apache 2.0) claude/google-ads-skills dalına eklendi; bağımsız denetim: zararlı içerik yok. validate ile AdMob denetimi (Yayın Öncesi Kontrol reklam maddesinin yerine): kimlik biçimleri doğru, Play derlemesinde test kimliği yok, aracı ağ ve ön yükleme API'si yok, SKAdNetwork uygulanmaz (yalnız Android). Bulgu: gerçek AdMob kimlikleri reklam_ayar.dart'ta depoda duruyor; kaynak notundaki 'yalnız GitHub Secrets' kuralıyla çelişiyor, karar Tuncay'da |
| 2026-12-06 | Tuncay | 1.1.8 Android telefonda denendi, 6/6 başarılı: orkide simge ve vurgular, destek adresi, renk körü kiremit (koyu tema), satın alma (lisans testi kartı; reklamlar ve Premium kartı kalktı, yeniden açınca kaldı), silip yükleyince Premium geri geldi, Google yedeğinden ilerleme ve eyalet geri geldi. 1. madde kapandı. Not: kapalı teste ücretli ekibin Google Grubu yanında "Test Ekibimiz" e-posta listesi de seçili olmalı |
| 2026-12-05 | Tuncay + Sohbet | 4. mağaza ekranı 4 dilde Play Console'a yüklendi, incelemeye gönderildi; 1.1.8'in testçilere açık olduğu doğrulandı, telefon deneme talimatı verildi |
| 2026-12-05 | Sohbet | Tuncay onayıyla PR #14 (4. mağaza ekranı) ana dala birleştirildi; sırada Play Console'a yükleme |
| 2026-12-05 | Sohbet | 4. mağaza ekranı 4 dilde üretildi (`tasarim/magaza/play/<dil>-4-ana.png`, 1080×1920 RGB), kontrol edildi; PR #14 açıldı, birleştirme onayı bekliyor |
| 2026-12-05 | Code | 4. mağaza ekranı ham çekimleri: `<dil>-ana.png` (tr, en, de, ar; ana sayfa, eyalet tr/en/ar NRW, de Bayern; örnek ilerleme 190/310 doğru, hazırlık %65; banner yok; 1080×2340) `sohbet/magaza-4-ekran` dalına, `tasarim/magaza/ham-cekim/`; kod değişikliği yok, main'e birleştirilmedi |
| 2026-12-05 | Sohbet | 4. mağaza ekranı (ana sayfa/hazırlık) için Code'a çekim mesajı verildi; araç desteği `sohbet/magaza-4-ekran` dalında. Sohbet devri: yeni proje sohbeti bu notla devam eder |
| 2026-12-05 | Tuncay + Sohbet | Mağaza görselleri ve orkide simge 4 dilde Play Console'a yüklendi, incelemeye gönderildi |
| 2026-12-05 | Sohbet | 16 mağaza görseli kesinleşti; LiD PR #13 ve site PR #3 birleştirildi. Sırada Play Console'a yükleme |
| 2026-12-05 | Sohbet | Tuncay onayıyla mağaza görselleri (PR #12) ve site kartı (site PR #2) ana dala birleştirildi; site yayında |
| 2026-12-05 | Sohbet | Mağaza görselleri: 12 ekran görüntüsü + 4 özellik grafiği Code'un gerçek çekimleriyle üretildi, bağımsız denetim düzeltmeleri yapıldı; site kartına 4 dilde yeni görüntüler kondu |
| 2026-12-05 | Code | Mağaza görselleri için 12 ham ekran görüntüsü (4 dil × soru/sinav/sonuc, 1080×2340) `sohbet/magaza-gorselleri` dalına, `tasarim/magaza/ham-cekim/`; kod değişikliği yok, main'e birleştirilmedi |
| 2026-12-05 | Sohbet | Mağaza görselleri tasarımı onaylandı, Code'a ham çekim mesajı verildi; stüdyo sitesinde LiD Koçu simgesi orkideye çevrildi, sarı çizgili görüntü gizlendi (birleştirme bekliyor) |
| 2026-12-03 | Tuncay | Ücretli test ekibinin listede olduğu doğrulandı, görev metni iletildi |
| 2026-12-03 | Sohbet | %15 hizmet ücreti maddesi kapandı (hesap düzeyinde zaten yapılmış); ücretli test ekibi için İngilizce görev metni hazırlandı |
| 2026-12-03 | Code | PR #11 (1.1.8+11 destek e-postası) Tuncay'ın talimatıyla main'e birleştirildi |
| 2026-12-01 | Code | 1.1.8+11 (destek-eposta): destek e-postası destek@demirgamesstudio.com (uygulama, web önizleme, CLAUDE.md, README, docs); ekran görüntüsü docs/ekran/1.1.8; PR #11 |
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
