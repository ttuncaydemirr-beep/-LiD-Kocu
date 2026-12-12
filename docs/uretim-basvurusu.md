# Üretim erişimi başvurusu – taslak (2. başvuru)

Durum: TASLAK. 13 Aralık 2026, Sohbet. Sırada ChatGPT GM ile ortak gözden geçirme, sonra CEO onayı.
Gönderim: "Üretime başvur" düğmesi açılınca (~15 Aralık; 13 Aralık itibarıyla 12 testçi 12 gündür kesintisiz kayıtlı).

İlkeler (13 Aralık ortak kararı):
- Yalnızca gerçekten yapılmış şeyler yazılır. Planlananlar "planlanan" diye ayrıca belirtilir.
- Testers Community'nin hazır cevapları kullanılmaz. Ücretli hizmet açıkça yazılır.
- Bilmediğimiz sayı uydurulmaz (cihaz sayısı, oturum sayısı vb.).

Cevaplar İngilizce yazılır, her birinin altında Türkçe anlamı vardır.

## Dayanak bilgiler

- Kapalı test: 12 Kasım 2026'da başladı. İlk üretim başvurusu reddedildi (inceleme 30 Kasım: "daha fazla test gerekli"); 14 gün kuralı yeniden başladı.
- 3 Aralık: ücretli test hizmeti (Testers Community) tutuldu. Testçiler iki Google Grubu üzerinden: stüdyonun kendi grubu ve Testers Community grubu.
- Testers Community yazılı raporu (13 Aralık): çeşitli cihaz ve Android sürümlerinde çökme veya kritik hata yok; öneriler: mağaza açıklamasında arama kelimeleri (ASO), ilk açılışta tanıtım turu, ana ekranda geri tuşuyla çıkış onayı.
- Kendi gerçek cihaz denemelerimiz: 6 Aralık (1.1.8, 6/6): satın alma (lisans test kartı), satın almanın geri yüklenmesi, Google yedeğinden ilerlemenin geri gelmesi, renk körü modu, destek adresi, simge. 13 Aralık (1.1.9, 4/4): not metni 2 dilde, BAMF dış bağlantısı, Premium ve ilerleme korunuyor.
- Kapalı test sırasında yayımlanan sürümler: 1.1.0 → 1.1.9 (versionCode 3 → 12).

## Sorular ve cevaplar

### 1. How did you recruit users for your closed test?

> We started the closed test on 12 November 2026 with a small group of testers we know personally. Our first production application was declined because the app needed more testing, so on 3 December we also hired a paid testing provider (Testers Community). Since then the closed test has run with two Google Groups: our own studio tester group and the provider's tester group.

TR: 12 Kasım'da tanıdığımız küçük bir testçi grubuyla başladık. İlk başvuru "daha fazla test" gerekçesiyle reddedilince 3 Aralık'ta ücretli bir test hizmeti de tuttuk. O günden beri test iki Google Grubu ile sürüyor.

### 2. How easy was it to recruit testers for your app?

> Seçenek: **Difficult** (Zor)

TR: Gerçekte kolay olmadı: süre bir kez baştan başladı ve ücretli hizmet gerekti.

### 3. Describe the engagement you received from testers during your closed test.

> Testers installed the app on a range of Android devices and OS versions and used its main features: browsing the 460 official catalogue questions with translations, taking 33-question mock exams, checking the readiness indicator on the home screen, switching between the four languages, and the Premium purchase flow. The provider delivered a written report, and we repeated the key flows ourselves on a real device after each update (purchase, restoring the purchase after reinstalling, and restoring study progress from a Google backup).

TR: Testçiler uygulamayı farklı cihaz ve Android sürümlerinde kurup ana özellikleri kullandı (sorular ve çeviriler, 33 soruluk deneme sınavları, hazırlık göstergesi, dil değiştirme, Premium satın alma). Hizmet yazılı rapor verdi; biz de her güncellemeden sonra ana akışları gerçek cihazda tekrar denedik.

### 4. Provide a summary of the feedback that you received from testers. Include how you collected the feedback.

> We collected feedback in two ways: a written test report from the testing provider, and our own structured test checklists on a real device after each release. The provider found no crashes or critical bugs across the devices and Android versions they used. Their suggestions were: make the store description easier to find in search, add a short walkthrough for first-time users, and confirm before the app closes when the back button is pressed on the home screen. Earlier in the closed test our own testing found a crash at app start (fixed in 1.1.2) and areas where colour contrast could be improved for colour-blind users (fixed in 1.1.1 and 1.1.7).

TR: Geri bildirimi iki yoldan topladık: hizmetin yazılı raporu ve her sürümden sonra gerçek cihazda kendi kontrol listemiz. Hizmet çökme veya kritik hata bulmadı; üç öneri verdi. Testin başında kendi denememizde açılışta çökme (1.1.2'de düzeltildi) ve renk körü kullanıcılar için kontrast sorunları (1.1.1 ve 1.1.7'de düzeltildi) bulduk.

### 5. Who is the intended audience for your app?

> Adults living in Germany who are preparing for the German citizenship test ("Leben in Deutschland" / Einbürgerungstest). The app is available in German, Turkish, English and Arabic, so learners can read each official German question together with a translation in their own language. It is not designed for children.

TR: Almanya'da yaşayan ve vatandaşlık testine hazırlanan yetişkinler. Uygulama 4 dilde; her resmî Almanca soru kullanıcının diliyle birlikte okunabiliyor. Çocuklara yönelik değil.

### 6. Describe how your app provides value to the users.

> LiD Koçu contains all 460 questions of the official BAMF question catalogue (300 general and 160 state-specific questions) with original translations and plain-language explanations written for this app. Users can study every question, take mock exams in the same 33-question format as the real test, see a readiness indicator based on their results, and review their mistakes. The questions and translations are free; an optional one-time Premium purchase removes ads and unlocks all explanations and unlimited mock exams. The app clearly states that it is not official and not affiliated with BAMF or any government agency.

TR: Resmî katalogdaki 460 sorunun tamamı (300 genel + 160 eyalet), uygulama için yazılmış çeviri ve açıklamalarla. Tüm soruları çalışma, gerçek sınavla aynı 33 soruluk deneme, sonuçlara göre hazırlık göstergesi, yanlışları tekrar. Sorular ve çeviriler ücretsiz; tek seferlik Premium isteğe bağlı. Resmî olmadığı açıkça yazılı.

### 7. How many installs do you expect your app to have in your first year?

> Seçenek: **1,000 – 10,000**

### 8. What changes did you make to your app based on what you learned during your closed test?

> During the closed test we released nine updates (1.1.1 to 1.1.9). The main changes were:
> - Fixed a crash at app start (1.1.2) and added an automatic start-up test to our build pipeline.
> - Improved accessibility and contrast, including a colour-blind mode (1.1.1, 1.1.7).
> - Added verification of Google Play purchases and limited device backups to the app's own study data (1.1.3, 1.1.5).
> - Added an in-app privacy policy link and a support e-mail address (1.1.3, 1.1.8).
> - Made the "not official" notice clearer: the app is not affiliated with BAMF or any government agency, and the BAMF website link is clearly marked as an external link (1.1.9).
> - Updated the store screenshots in all four languages.
> Based on the provider's report, we have planned an improved store description, a short first-launch walkthrough and a back-button exit hint for the next update after launch.

TR: Test sırasında 9 güncelleme çıkardık: açılış çökmesi düzeltmesi ve otomatik açılış testi; erişilebilirlik ve renk körü modu; satın alma doğrulaması ve yedeğin yalnızca çalışma verisiyle sınırlanması; gizlilik bağlantısı ve destek e-postası; daha açık "resmî değil" notu; 4 dilde yeni mağaza görselleri. Hizmetin önerileri (mağaza açıklaması, tanıtım turu, geri tuşu uyarısı) yayından sonraki ilk güncelleme için planlandı.

> NOT (ASO P1): Mağaza açıklaması başvurudan önce yenilenirse son cümledeki "improved store description" "planned" kısmından çıkarılıp yapılanlar listesine alınır.

### 9. How did you decide that your app is ready for production?

> The app has been in closed testing since 12 November, and since the first review at least 12 testers have stayed enrolled for 14 days without interruption. The provider's report found no crashes or critical bugs, and our own real-device tests of the latest version passed, including the purchase, purchase restore and backup restore flows. The privacy policy, data safety form, ads consent and the "not official" notice are in place in all four languages.

TR: 12 Kasım'dan beri kapalı testte; ilk incelemeden sonra en az 12 testçi 14 gün kesintisiz kaldı. Hizmet çökme ya da kritik hata bulmadı; son sürümün gerçek cihaz denemeleri (satın alma, geri yükleme, yedek) geçti. Gizlilik politikası, veri güvenliği formu, reklam rızası ve "resmî değil" notu 4 dilde hazır.

### 10. What did you do differently this time?

> After the first review we changed how we test: we added a paid testing provider so that a larger and more varied group of testers used the app continuously for 14 days, we received a written report covering different devices and Android versions, and we tested the purchase and restore flows on a real device after every release. We also released two more updates during this period (1.1.8 and 1.1.9) and refreshed the store listing screenshots.

TR: İlk incelemeden sonra test biçimini değiştirdik: ücretli hizmetle daha geniş ve çeşitli bir grup 14 gün kesintisiz kullandı, farklı cihazları kapsayan yazılı rapor aldık, her sürümden sonra satın alma ve geri yüklemeyi gerçek cihazda denedik. Bu dönemde 2 güncelleme daha çıkardık ve mağaza görsellerini yeniledik.

## Gönderimden önce kontrol (P0 son uyum kontrolü)

- [ ] Kontrol panelinde "14 gündür kesintisiz kayıtlı" ve "Üretime başvur" düğmesi açık
- [ ] Veri güvenliği formu güncel (reklam, Analytics, Remote Config; hesap yok)
- [ ] Gizlilik politikası adresi: https://ttuncaydemirr-beep.github.io/privacy/lid-kocu/
- [ ] Mağaza açıklaması ve ekran görüntüleri onaylı (4 dil)
- [ ] İçerik derecelendirmesi, hedef kitle (18+), reklam içerir = Evet
- [ ] Cevaplar ChatGPT GM ile gözden geçirildi, CEO onayladı
