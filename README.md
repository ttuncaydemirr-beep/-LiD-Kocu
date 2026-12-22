# LiD Koçu

Almanya vatandaşlık testine ("Leben in Deutschland") Türkçe, İngilizce, Almanca ve Arapça hazırlık uygulaması.
Resmî değildir; BAMF veya başka bir devlet kurumuyla bağlantılı değildir. Destek: destek@demirgamesstudio.com

| Klasör | İçerik |
|---|---|
| `flutter/lid_kocu/` | **Asıl uygulama** (Flutter, Android kimliği `com.lidkocu.app`). Play Store'a buradan derlenir. |
| `web/` | Web önizleme ve tüm verinin kaynağı. Kurallar önce burada denenir. |
| `tasarim/` | Tasarım belirteçleri (`tokens.json`: renkler, yazı, boşluk, köşe). Renkler yalnızca burada değiştirilir; `python3 web/tools/derle.py` Flutter `renk.dart`, web renkleri ve Android `colors.xml`'i üretir. |
| `web/veri/` | Resmî katalog metni (Stand 07.05.2025), cevap anahtarı, özgün çeviri ve açıklamalar |
| `.github/workflows/derle.yml` | Her gönderimde analiz, test, deneme APK ve Play AAB |

## Veri
- Soru ve şık metinleri resmî BAMF PDF'inden alınmıştır. PDF doğru cevabı içermez: anahtar, iki bağımsız çözümle karşılaştırılarak kurulmuştur.
- Görselli 43 soruda fotoğraf ve arma yerine PDF'teki resmî görsel açıklamaları kullanılır (telif ve arma kullanım izinleri nedeniyle).
- Çeviri ve açıklamalar bu projede yazılmıştır; üçüncü taraf çeviri kullanılmaz.
- Veri değişince: `python3 web/tools/derle.py` (web önizlemesini ve Flutter varlıklarını birlikte günceller).
- Cevabı zamanla değişen sorular: 72, 73, 75, 236 (`lib/core/veri.dart` > `guncelSorular`).

## Satış modeli
Sorular ve çevirileri ücretsiz. Ücretsiz: 2 deneme sınavı + her gün 1 (hak sınav bitince düşer), ilk 20 sorunun
ve günün sorusunun açıklaması, her sınavın ilk 3 yanlışının açıklaması. Tek seferlik **Premium** (ürün kimliği `premium`):
**reklamsız**, tüm açıklamalar, sınırsız deneme, yanlışların tamamı, Almanca sesli dinleme. Fiyat Play Console'da belirlenir.

**Reklam (AdMob, yalnızca Premium olmayanlara; karar: `docs/reklam-karari.md`).** Premium'da reklam SDK'sı ve rıza formu
hiç başlatılmaz; satın alma anında bütün reklamlar kalkar. İlk gün muafiyeti yok.
1. **Ödüllü:** günlük ücretsiz hak bitince Deneme sınavı ekranında "Reklam izle, 1 deneme daha aç". Reklam tamamen
   izlenince 1 ek hak (kalıcı, sınav bitince düşer; önce günün ücretsiz hakkı kullanılır). Günde en çok 3.
2. **Geçiş:** her deneme sınavı sonucundan sonra 1 kez; sonuç ekranı çizildikten ~1 sn sonra, yüklüyse. Sınav sırasında
   ve açılışta asla.
3. **Banner:** ana sayfada Premium kartının altında tek anchored adaptive banner (yeri önceden ayrılır, üstünde 24 dp boşluk).
   Sınav, çalışma kartları ve satın alma ekranında yok.
- **Rıza:** Google UMP (AB/AEA/İsviçre). Reklam yalnızca `canRequestAds` true iken istenir; gerekiyorsa alt bilgide
  "Gizlilik seçenekleri".
- **Remote Config** (varsayılanlar kodda): `reklam_banner_acik`, `reklam_gecis_acik`, `reklam_odullu_acik` (true),
  `kontrol_grubu_orani` (0.5). İlk açılışta kalıcı rastgele sayı < oran ise kullanıcı **reklamsız kontrol grubu**dur:
  banner ve geçiş görmez, ödüllü seçeneği görür. Analytics user property `reklam_grubu` = `reklamli` | `kontrol`.
- **Analytics olayları:** `sinav_basladi`, `sinav_bitti` (puan, gecti), `premium_ekrani`, `satin_alma`, `odullu_izlendi`,
  `gecis_gosterildi`, `banner_yuklendi`, `banner_yuklenemedi`.
- **Kimlikler:** AdMob uygulama ve 3 birim kimliği yalnızca `flutter/lid_kocu/lib/services/reklam_ayar.dart` içinde.
  Boşken Play derlemesinde reklam yüklenmez; debug ve Deneme APK Google test reklamlarını gösterir.
- **Firebase:** `flutter/lid_kocu/android/app/google-services.json` (depoya konur) veya Actions gizli değeri
  `GOOGLE_SERVICES_JSON` (dosyanın içeriği). Yoksa uygulama Firebase'siz çalışır, olaylar boşa düşer.

Mağaza metinleri (4 dil): `docs/magaza-kaydi.md`. Gizlilik: `docs/gizlilik.html` (GitHub Pages).

## Derleme (GitHub Actions)
`main` dalına her gönderimde **Derle** iş akışı çalışır:
1. Veri kontrolü, `flutter analyze`, `flutter test`
2. **Deneme APK** → Actions > son çalışma > Artifacts > "lid-kocu-deneme-apk" (GitHub'a giriş gerekir; 14 gün saklanır).
   İndirilen zip açılıp telefona kurulur (satın alma bu dosyada çalışmaz). Herkese açık Releases'e konmaz.
3. İmza anahtarı ekliyse **Play AAB** → Actions > son çalışma > Artifacts > `lid-kocu-play-aab`
   (Play AAB yalnızca `main` dalına gönderimde üretilir; elle çalıştırma ve dallar AAB üretmez.)

### İmza anahtarı
Settings > Secrets and variables > Actions altına dört gizli değer eklenir:
`KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS` (`upload`), `KEY_PASSWORD`.
Anahtar dosyası (`.jks`) ve şifresi depoya **konmaz**; iki güvenli yerde yedeklenir.

## Play Store'a ilk yükleme
1. Play Console > Uygulama oluştur: ad "LiD Koçu", varsayılan dil Türkçe, uygulama, ücretsiz.
2. Kapalı test kanalına AAB yükle; 12+ test kullanıcısını ekle, 14 gün kesintisiz test.
3. Para kazanma > Uygulama içi ürünler: kimliği `premium` olan tek seferlik ürün, etkin.
4. Mağaza kaydında ve uygulama açıklamasında "resmî değildir" uyarısı, resmî kaynak bağlantısı; BAMF logosu kullanılmaz.
5. Her yeni yüklemede `flutter/lid_kocu/pubspec.yaml` içindeki `version: X.Y.Z+N` sayısını (N) 1 artırın.

## Yayın öncesi açık işler
- Türkçe ve Arapça metinleri birer anadil konuşuru okuyacak.

Tamamlananlar (12.11.2026): şüpheli 9 sorunun cevabı (73, 98, 173, 184, 297, bremen-9, nordrhein-westfalen-4,
saarland-4, brandenburg-1) resmî BAMF test merkezinde kontrol edildi, hepsi doğru. Satın alma (promosyon koduyla)
kapalı test sürümünde gerçek telefonda denendi, Premium açıldı. Mağaza kaydı 4 dilde hazır.

## Sürüm notları
**1.1.11+14 (22.12.2026, yayınlanmadı)**
- Reklam içeriği üst sınırı G: reklam SDK'sı başlamadan önce uygulanır, uygulanamazsa reklam açılmaz (`lib/services/reklam_siniri.dart`).

**1.1.10+13 (22.12.2026)**
- Google izin formunun çıkmadığı ülkelerde (Türkiye dahil) reklam istekleri kişiselleştirilmez
  (`lib/services/ad_personalization.dart`); Analytics'in reklam kişiselleştirme sinyali de kapalı (`reklam_karar.dart`).

**1.1.9+12 (09.12.2026)**
- Play yanıltıcı davranış politikası (devlet mühürleri): ilk ekrandaki ve alt bilgideki not 4 dilde "BAMF veya başka bir devlet
  kurumuyla bağlantılı değildir" oldu (eskiden "temsil etmez"). Alt bilgideki "Resmî test merkezini aç" bağlantısının adı
  "BAMF'ın resmî sitesi (dış bağlantı)" oldu; adres aynı. Test: `test/resmi_degil_test.dart`.

**1.1.8+11 (01.12.2026)**
- Destek e-postası destek@demirgamesstudio.com oldu.

**1.1.7+10 (29.11.2026)**
- Renk körü koyu temada yanlış rengi kiremit (#ff8f66).
- Zemini #4d2418 (`tasarim/tokens.json`, yalnızca cvd-dark). Renk körü açık tema ve diğer temalar değişmedi.

**1.1.6+9 (29.11.2026)**
- Vurgu rengi sarıdan orkideye, yeni simge.
- İşaret rengi #d9a9f0, üstündeki yazı #2a0f3a (`tasarim/tokens.json`). Simge `tasarim/lid-kocu-simge.svg`'den
  `node tasarim/simge-uret.js` ile üretilir; Play simgesi `tasarim/lid-kocu-simge-512.png`.

**1.1.5+8 (ikinci güvenlik denetimi, 28.11.2026)**
- Satın alma imzası doğrulaması açık: Play lisans anahtarı `lib/services/billing_ayar.dart` içinde.
- Telefon yedeğine ve cihaz aktarımına yalnızca uygulamanın kendi kaydı (`FlutterSharedPreferences.xml`) girer;
  AdMob/UMP rıza kaydı ve Firebase kimlik dosyaları girmez.
- CI: `pubspec.lock` güncel ve zorunlu (`--enforce-lockfile`); imza işinde anahtar dosyaları her durumda silinir;
  Deneme APK herkese açık Releases'e konmaz (yalnız Artifacts); Dependabot haftalık öneri açar.

**1.1.3+6 (güvenlik denetimi düzeltmeleri)**
- Uygulama içi "Gizlilik politikası" bağlantısı (alt bilgi, 4 dil).
- Satın alma imzası yerelde doğrulanır (`lib/services/imza_dogrula.dart`, saf Dart, `pointycastle`). Lisans anahtarı
  `lib/services/billing_ayar.dart` > `playLisansAnahtari` içine yapıştırılır (Play Console > Para kazanma kurulumu > Lisanslama);
  **boşsa doğrulama atlanır**, davranış eskisi gibidir.
- CI: action'lar tam commit SHA'sına bağlandı; iş akışı varsayılan salt okunur; imza anahtarı yalnızca main'e push'ta çalışan
  `imza-aab` işinde; Deneme APK sürümü ayrı işte; AAB imzalayanı `keytool` ile denetlenir ("Android Debug" ise kırmızı).
- Gizlilik metni: teşhis bilgileri (çökme ve performans) ve Firebase Installations/Remote Config'in rıza ekranından önce çalışabildiği eklendi.
