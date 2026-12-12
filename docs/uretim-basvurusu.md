# Üretim erişimi başvurusu – son metin (2. başvuru)

Durum: ChatGPT GM nihai kararı MUTABIK, CEO onayladı (13 Aralık, PR #23).
Gönderim: "Üretime başvur" düğmesi açılınca (~15 Aralık). Her serbest cevap Play'in yaklaşık 300 karakter sınırına göre yazıldı (hepsi ≤ 290).

İlkeler: yalnız yapılmış şeyler; harici testçi bulguları ile kendi testlerimiz ayrı; ücretli hizmet açık; uydurma sayı yok; Testers Community hazır cevapları kullanılmadı.

## Cevaplar (kutulara İngilizce metin yapıştırılır)

### 1. How did you recruit users for your closed test?

```
We began on 12 Nov with testers we know personally. After our first application was declined for more testing, we hired a paid testing provider (Testers Community) on 3 Dec. Since then two Google Groups take part: our studio's own tester group and the provider's group.
```
(269 karakter)

TR: 12 Kasım'da tanıdığımız testçilerle başladık. İlk başvuru 'daha fazla test' gerekçesiyle reddedilince 3 Aralık'ta ücretli test hizmeti tuttuk. O günden beri iki Google Grubu katılıyor: stüdyonun kendi grubu ve hizmetin grubu.

### 2. How easy was it to recruit testers for your app?

Seçenek: **Difficult** (Zor)

### 3. Describe the engagement you received from testers during your closed test.

```
Provider testers used the app on various Android devices and versions and sent a written report. We ourselves tested purchase, purchase restore after reinstall, backup restore, colour-blind mode and four languages on a real device after recent updates (1.1.8, 1.1.9).
```
(267 karakter)

TR: Hizmetin testçileri uygulamayı farklı Android cihaz ve sürümlerinde kullanıp yazılı rapor verdi. Satın alma, silip yükleyince geri yükleme, yedekten geri yükleme, renk körü modu ve 4 dili son güncellemelerden (1.1.8, 1.1.9) sonra gerçek cihazda biz test ettik.

### 4. Provide a summary of the feedback that you received from testers. Include how you collected the feedback.

```
Two sources: (1) the provider's written report: no crashes or critical bugs found in their testing; suggestions: better store text, first-launch walkthrough, back-button exit prompt. (2) Our own checks: a start-up crash (fixed in 1.1.2) and low contrast for colour-blind users (fixed).
```
(285 karakter)

TR: İki kaynak: (1) hizmetin yazılı raporu: kendi testlerinde çökme veya kritik hata bulunmadı; öneriler: mağaza metni, ilk açılış turu, geri tuşu çıkış uyarısı. (2) Kendi kontrollerimiz: açılış çökmesi (1.1.2'de düzeltildi) ve renk körü kullanıcılar için düşük kontrast (düzeltildi).

### 5. Who is the intended audience for your app?

```
Adults in Germany preparing for the Leben in Deutschland test: those taking it in the integration course and those who need it for citizenship (Einbürgerungstest). Each official German question can be read with a Turkish, English or Arabic translation. Not for children.
```
(270 karakter)

TR: Almanya'da Leben in Deutschland testine hazırlanan yetişkinler: testi entegrasyon kursunda girenler ve vatandaşlık için ihtiyaç duyanlar (Einbürgerungstest). Her resmî Almanca soru Türkçe, İngilizce veya Arapça çeviriyle okunabilir. Çocuklara yönelik değil.

### 6. Describe how your app provides value to the users.

```
All 460 questions of the official BAMF catalogue (300 general, 160 state) with our own translations and explanations; 33-question mock exams (30 general + 3 state) as in the real test; readiness score; mistake review. Questions are free; one-time Premium removes ads. Not official.
```
(281 karakter)

TR: Resmî BAMF kataloğunun 460 sorusu (300 genel, 160 eyalet), kendi çeviri ve açıklamalarımızla; gerçek sınavdaki gibi 33 soruluk denemeler (30 genel + 3 eyalet); hazırlık puanı; yanlışları tekrar. Sorular ücretsiz; tek seferlik Premium reklamları kaldırır. Resmî değil.

### 7. How many installs do you expect your app to have in your first year?

Seçenek: **1,000 – 10,000**

### 8. What changes did you make to your app based on what you learned during your closed test?

```
In-app (1.1.1–1.1.9): fixed a start-up crash and added an automatic start test; colour-blind mode and contrast; Play purchase verification; backup limited to study data; privacy link, support e-mail; clearer not-affiliated-with-BAMF notice. Store: new screenshots in 4 languages.
```
(279 karakter)

**ASO onaylanırsa kullanılacak 8. cevap** (mağaza metinleri gönderim gününden önce Google'dan onay alırsa; onay yoksa yukarıdaki metin kalır):

```
In-app (1.1.1–1.1.9): fixed a start-up crash and added an automatic start test; colour-blind mode and contrast; Play purchase verification; backup limited to study data; privacy link, support e-mail; clearer not-affiliated-with-BAMF notice. Store: new screenshots and texts in 4 languages.
```
(289 karakter)

TR: … Mağaza: 4 dilde yeni ekran görüntüleri ve metinler.

TR: Uygulama içi (1.1.1–1.1.9): açılış çökmesi düzeltildi ve otomatik açılış testi eklendi; renk körü modu ve kontrast; Play satın alma doğrulaması; yedek yalnız çalışma verisiyle sınırlı; gizlilik bağlantısı, destek e-postası; daha açık 'BAMF ile bağlantılı değil' notu. Mağaza: 4 dilde yeni ekran görüntüleri.

### 9. How did you decide that your app is ready for production?

```
Since 12 Nov in closed test; Play Console shows 12+ testers opted in for 14 days. No crashes or critical bugs in the provider's report; the start-up crash was fixed. On real devices purchase, restore and backup passed (1.1.8) and 1.1.9 changes were checked. Privacy policy in 4 languages.
```
(288 karakter)

TR: 12 Kasım'dan beri kapalı testte; Play Console 14 gündür 12+ testçinin kayıtlı olduğunu gösteriyor. Hizmetin raporunda çökme veya kritik hata yok; açılış çökmesi düzeltildi. Gerçek cihazda satın alma, geri yükleme ve yedek geçti (1.1.8), 1.1.9 değişiklikleri kontrol edildi. Gizlilik politikası 4 dilde.

### 10. What did you do differently this time?

```
After the first review we added a paid testing provider on 3 Dec, received a written report covering different Android devices and versions, did more real-device checks, released 1.1.8 and 1.1.9, updated store screenshots and documented feedback to plan usability improvements.
```
(277 karakter)

TR: İlk incelemeden sonra 3 Aralık'ta ücretli test hizmeti ekledik, farklı Android cihaz ve sürümlerini kapsayan yazılı rapor aldık, ek gerçek cihaz kontrolleri yaptık, 1.1.8 ve 1.1.9'u yayımladık, mağaza görsellerini güncelledik ve kullanılabilirlik iyileştirmelerini planlamak için geri bildirimleri belgeledik.

## ChatGPT GM revizyonları ve doğrulama (13 Aralık)

- S3: Premium satın alma yalnız bizim testimiz olarak yazıldı; 'after each update' yerine 'after recent updates (1.1.8, 1.1.9)'.
- S4: harici rapor ile kendi bulgularımız ayrıldı; 'çökme yok' raporun kapsamıyla sınırlandı.
- S5: entegrasyon kursunda LiD testine girenler eklendi; iki kullanım ayrı anlatıldı.
- S6: kaynak kodla doğrulandı: deneme 30 genel + 3 eyalet (`lib/core/veri.dart`), 460 soru, ücretsiz/Premium ayrımı README ile aynı.
- S8: uygulama içi ve mağaza değişiklikleri ayrıldı. Teknik ifadeler doğrulandı: imza doğrulama `lib/services/imza_dogrula.dart`; emülatörde açılış testi `.github/workflows/derle.yml`; yedek kuralları AndroidManifest `backup_rules` / `data_extraction_rules`. ASO başvurudan önce biterse eklenir.
- S9: 'latest version' kaldırıldı (satın alma/geri yükleme 1.1.8'de, 1.1.9'da değişiklikler kontrol edildi); 'veri güvenliği 4 dilde' kaldırıldı, yalnız gizlilik politikası 4 dilde. 14 gün cümlesi yalnız gönderim günü Play Console doğruladıysa kullanılır.
- S10: ChatGPT GM'nin önerdiği metin kullanıldı (kesintisiz kayıt ≠ kesintisiz kullanım).
- BAMF içeriği ve kullanım hakkı: soru kataloğu Einbürgerungstestverordnung'un (EinbTestV) Anlage 1'idir (gesetze-im-internet.de/einbtestv/anlage_1.html); yönetmelik eki olarak § 5 Abs. 1 UrhG'ye göre resmî eser, telif korumasız (DPMA: kanun, yönetmelik ve resmî duyurular korunmaz). Çeviri ve açıklamalar bu projede yazıldı; BAMF logosu/arma yok; görselli 43 soruda fotoğraf yerine resmî metin açıklamaları. Not: hukuki görüş değildir, avukat teyidi alınmadı.

## Gönderim günü kontrol listesi (P0)

- [ ] Kontrol paneli: "14 gündür kesintisiz kayıtlı" ve "Üretime başvur" düğmesi açık (değilse 9. cevaptaki 14 gün cümlesi kullanılmaz, başvuru beklenir)
- [ ] Testçiler başvuru incelemesi bitene kadar gruptan çıkmaz
- [ ] Veri güvenliği formu SDK'larla uyumlu (AdMob, Firebase Analytics, Remote Config; hesap yok; reklam içerir = Evet)
- [ ] Gizlilik politikası: https://ttuncaydemirr-beep.github.io/privacy/lid-kocu/
- [ ] Hedef kitle 18+, içerik derecelendirmesi tamam
- [ ] Her kutu ≤ 300 karakter (Play kabul etmezse Sohbet kısaltır)
- [ ] 8. cevap: Play Console'da mağaza metni onaylı mı? Onaylıysa "ASO onaylanırsa" metni, değilse ilk metin
- [ ] CEO onayı
