// Reklam içeriği üst sınırı.
// Uygulamanın Play içerik derecesi 3+/Everyone; reklam bunu aşamaz (Google Play reklam politikası, ortak yaş güvenliği
// standardı madde 8). AdMob hesap düzeyi sınırı daha geniş olduğu için sınır burada açıkça yazılır.
// Sınır uygulanamazsa reklam başlatılmaz: çağıran taraf bunu initialize()'dan ÖNCE bekler.
import 'package:google_mobile_ads/google_mobile_ads.dart';

/// 'G' = genel izleyici.
final RequestConfiguration reklamSiniri = RequestConfiguration(maxAdContentRating: MaxAdContentRating.g);

Future<void> reklamSiniriniUygula() => MobileAds.instance.updateRequestConfiguration(reklamSiniri);
