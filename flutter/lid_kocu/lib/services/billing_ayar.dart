// LiD Koçu — Play satın alma imzası doğrulaması için genel anahtar.
//
// Play Console > Para kazanma kurulumu > Lisanslama'dan kopyala.
// ("Play Faturalandırma için lisans anahtarı": uzun, tek satırlık base64 metin.)
// Bu bir GENEL anahtardır, sır değildir; depoya yazılması güvenlidir.
//
// Boşsa doğrulama atlanır ve satın alma davranışı değişmez. Doluysa imzası tutmayan satın alma/geri yükleme
// kaydı "gerçek değil" sayılır: Premium verilmez ve onaylanmaz (bkz. imza_dogrula.dart, billing.dart).
// Yanlış yapıştırılmış bir anahtar gerçek alımları da reddeder; yapıştırdıktan sonra Play'in dahili test
// kanalında bir satın alma deneyin. (test/imza_dogrula_test.dart anahtarın çözülebildiğini de sınar.)
const String playLisansAnahtari =
    'MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAnCWq3WXnvzlpZQfHC7Jgt5nvrqSfK2/2eBaFXCG40w8Mzki+lpJPSdY1kF2n/mg1kEvfTUq6hVsQnpMM9jiXkxyvlGAWjoO68j3l1pDZjsdW6bJNe3qJq/ksU/kyjbu8sWz50Y77ClYeSwkGmIYXVjYSqNPxW4AX3IaOVbGKd2nyXIiwp4gRfxWs4UgReWGh0Ne7vyLBI1t6bVcCEZ3jFHcxGfSGD1xBchCtHr4zq4s/Y2nUyZbJmylDBDAHCqtG8sMib4QYn2CTGTb9WN8aWL01wxBMCrcIgLCetNZJ+mMo9lZnRNL8hA11tNKTU0XfHGwlWjc3vrK8Un28diwKBwIDAQAB';
