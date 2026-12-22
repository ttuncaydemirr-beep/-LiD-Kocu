import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';
import 'package:lid_kocu/services/reklam_siniri.dart';

void main() {
  test('reklam içeriği üst sınırı G (uygulama 3+ dereceli)', () {
    expect(reklamSiniri.maxAdContentRating, MaxAdContentRating.g);
  });

  test('sınır reklam SDK\'sı başlatılmadan önce uygulanır', () {
    final kod = File('lib/services/reklam.dart').readAsStringSync();
    final sinir = kod.indexOf('await reklamSiniriniUygula();');
    final baslat = kod.indexOf('await MobileAds.instance.initialize();');
    expect(sinir, isNonNegative);
    expect(baslat, greaterThan(sinir));
  });
}
