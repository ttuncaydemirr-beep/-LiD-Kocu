// Play "yanıltıcı davranış" politikası (devlet mühürleri, Aralık 2026): uygulama 4 dilde resmî olmadığını ve
// BAMF ya da başka bir devlet kurumuyla bağlantılı olmadığını açıkça söyler; dış bağlantının adı BAMF sitesine
// gittiğini belirtir. Metinler değişirse bu test, notun anlamını koruyup korumadığını hatırlatır.
import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter_test/flutter_test.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  late Map<String, dynamic> metin;
  setUpAll(() async {
    metin = jsonDecode(await rootBundle.loadString('assets/metin.json')) as Map<String, dynamic>;
  });

  const bekleme = {
    'tr': ['resmî değildir', 'bağlantılı değildir'],
    'en': ['not official', 'not affiliated'],
    'de': ['nicht amtlich', 'keiner Verbindung'],
    'ar': ['غير رسمي', 'لا يرتبط'],
  };
  const disBaglanti = {'tr': 'dış bağlantı', 'en': 'external link', 'de': 'externer Link', 'ar': 'رابط خارجي'};

  for (final dil in bekleme.keys) {
    test('$dil: "resmî değil, bağlantılı değil" notu ve BAMF dış bağlantı adı', () {
      final m = metin[dil] as Map<String, dynamic>;
      final dis = m['dis'] as String;
      for (final parca in [...bekleme[dil]!, 'BAMF']) {
        expect(dis, contains(parca), reason: '$dil dis');
      }
      final baglanti = m['testCenter'] as String;
      expect(baglanti, contains('BAMF'), reason: '$dil testCenter');
      expect(baglanti, contains(disBaglanti[dil]!), reason: '$dil testCenter');
    });
  }
}
