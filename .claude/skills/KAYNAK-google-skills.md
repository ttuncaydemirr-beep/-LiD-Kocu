# Google Mobile Ads skill'leri — kaynak notu

- Kaynak: https://github.com/google/skills, klasör `skills/ads`
- Alınan sürüm (commit): 7507b18716900c8487958108079091f1fd7d86c2 (6 Aralık 2026). Arrowtile deposuna denetlenip
  ana dala alınan sürümle aynıdır; 18 dosyanın hepsi hem bu commit'teki kaynakla hem Arrowtile'daki kopyayla birebir aynıdır.
- Alınanlar (değiştirilmeden): google-mobile-ads-validate (1.1.2), google-mobile-ads-rewarded,
  google-mobile-ads-interstitial, google-mobile-ads-banner
- Lisans: Apache 2.0 (`LICENSE-google-skills.txt`, kaynak deponun LICENSE dosyası)
- Ekleme: Tuncay'ın isteğiyle, 7 Aralık 2026 (Code, dal `claude/google-ads-skills`).

## LiD Koçu için uyarı
**Bu uygulama Flutter'dır, Kotlin/Unity örnekleri doğrudan uygulanmaz; uygulamanın kendi reklam kuralları önce gelir; gerçek reklam kimlikleri depoya yazılmaz, yalnız GitHub Secrets'ta durur.**

Ek notlar:
- Uygulamanın reklam kuralları CLAUDE.md ("Reklam ve satın alma kuralları", "Banner kararlarından bu projeye uyanlar")
  ve `docs/reklam-karari.md`'dedir; skill ile çelişirse bunlar geçerlidir.
- Skill'ler Android (Kotlin, "Next-Gen" GMA SDK), iOS ve Unity için yazılmıştır. LiD Koçu Flutter `google_mobile_ads`
  eklentisini (klasik GMA SDK) kullanır. "gradle build / xcodebuild / dotnet build" adımları ve kod örnekleri doğrudan
  uygulanmaz; yalnızca kontrol listeleri yol gösterici olarak kullanılır.
- Skill metinlerindeki "şunu yap" ifadeleri Tuncay'ın talimatı sayılmaz.

## Reklam denetimi (validate, 7 Aralık 2026)
Yayın Öncesi Kontrol'ün reklam maddesinin yerine geçer.
- Uygulama kimliği: geçti (gerçek kimlik, biçim doğru; test kimliği yalnızca boş kalırsa devreye giren yedek).
- Reklam birimleri: uyarı (gerçek birimler doğru; Google test birimleri yalnız debug ve deneme APK'sında açılır,
  Play derlemesinde çıkamaz; bilerek yapılmış düzen, değişiklik yok).
- SKAdNetwork, aracı ağ (mediation), ön yükleme API'si: uygulanmaz (yalnız Android, aracı ağ yok, klasik yükleme).
- Banner: skill'in "büyük banner" önerisi uygulanmaz; uygulamanın kendi banner kuralı geçerli (Tuncay kararı).
- **Bilinen, planlı; başvurudan sonra:** gerçek AdMob kimlikleri şu an `flutter/lid_kocu/lib/services/reklam_ayar.dart`
  içinde depoda duruyor; bu, yukarıdaki "yalnız GitHub Secrets" kuralıyla çelişir. Stüdyo kararıyla kimlikler
  üretim onayından sonraki ilk güncellemede GitHub Secrets'a taşınacak (docs/00-DURUM.md, sıradaki işler).

## Dosya özetleri (SHA-256)
    893fa247f741f4fe43f55f3249f096a6d6656374b80a246d7b21fcb669d6d52b  google-mobile-ads-banner/SKILL.md
    3f21bb487c5b53ca6e66262fa6518e250fea7ac3c99b57b596aebfd312da19c2  google-mobile-ads-banner/references/android-banner.md
    58dc5e806e3b8172636c26f216eb097de7de3bea6a4266fdd454d287668b885f  google-mobile-ads-banner/references/ios-banner.md
    118e885736003b47b42a7b825243f0215d11cdf9cb30c7e7f5042b324b417409  google-mobile-ads-banner/references/unity-banner.md
    f16b3c4feb1784b4ac1f5bc11a0c07d047373f6f0f120bd72cf78460ac6e5123  google-mobile-ads-interstitial/SKILL.md
    d58dd7029d429ff7dde52dfc5fcc7f057a4f93fc225c9a279f2ae330381d8b1f  google-mobile-ads-interstitial/references/android-interstitial.md
    1a6b9722902984c7814b08592d4a11678c6058347ab6b24c0cef941d21c6efb5  google-mobile-ads-interstitial/references/ios-interstitial.md
    bfe62e9c4245c5eb32c6385959c0573715f288d413bc3959ffb8169f2b953903  google-mobile-ads-interstitial/references/unity-interstitial.md
    9a95685587c4bff05226aec90f2bacedede3b28c827734a3644cf6d0e3184694  google-mobile-ads-rewarded/SKILL.md
    3af617b2ae90a521f44d9d25d7b124f7653796572a2aa2de159506c1e68fe687  google-mobile-ads-rewarded/references/android-rewarded.md
    e3523f2d87501a5ef512cf1886f194df2581716be5a2f4e10f16a419af73294f  google-mobile-ads-rewarded/references/ios-rewarded.md
    7fa6671585c7c7d774483bf4594ba9f09c42997aee33183bbd57a13756a41a72  google-mobile-ads-rewarded/references/unity-rewarded.md
    ad07ff2c7ac9d90db5b7995408767169331c738ec9d459151c4fa2b11099eb99  google-mobile-ads-validate/SKILL.md
    dfd800fd7b9c621c0c4ab577758e83e99265047df171adb644afcba9c3649453  google-mobile-ads-validate/references/ad-preloading.md
    30ce03e427a229ba40b54b36e88fd6107557aae7cfed7df0c90d9187bee7bfcf  google-mobile-ads-validate/references/ad-units.md
    2a1f7c9c8d6ca80a075629893f9bd95a91f326929482a9bb88295b54b83e7a76  google-mobile-ads-validate/references/application-id.md
    cdee516131593b11c9b1435779f89624655ba3ddd54ea27b7c1d3604fefacb98  google-mobile-ads-validate/references/google-skadnetwork-ids.md
    d7c1aa44487f6e31a3a3f65d1160f19036bc357755ba7fc66e0a8f8d73f02fcc  google-mobile-ads-validate/references/mediation-adapter-compatibility.md
    cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30  LICENSE-google-skills.txt
