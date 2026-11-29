// LiD Koçu — uygulama simgesini tasarim/lid-kocu-simge.svg'den üretir.
// Çalıştırma (depo kökünden):  node tasarim/simge-uret.js
// Gerekenler: Node ve Playwright + Chromium (Claude Code bulut ortamında hazır kurulu). Uygulamaya paket eklemez.
//
// Üretilenler:
//  - android/.../mipmap-*/ic_launcher.png          eski tip kare simge (yuvarlak köşeli mavi kare + kutu)
//  - android/.../mipmap-*/ic_launcher_round.png    yuvarlak simge (SVG'nin kendisi)
//  - android/.../mipmap-*/ic_launcher_background.png  uyarlanabilir simge arka planı (düz mavi)
//  - android/.../mipmap-*/ic_launcher_foreground.png  uyarlanabilir simge ön katmanı (kutu + onay işareti)
//  - android/.../mipmap-*/ic_launcher_monochrome.png  Android 13+ temalı simge: renksiz, beyaz kutu, onay işareti oyuk
//  - tasarim/lid-kocu-simge-512.png                Play Console simgesi (512x512, tam kare; köşeyi Play keser)
// Ölçüler: SVG 192 birimlik; uyarlanabilir katmanlar 108 dp tuvalde aynı ölçekle (432 px'de 2,25 kat) ortalanır.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const kok = path.resolve(__dirname, '..');
const svg = fs.readFileSync(path.join(__dirname, 'lid-kocu-simge.svg'), 'utf8');
const al = (re, ad) => {
  const m = svg.match(re);
  if (!m) throw new Error(`SVG'de ${ad} bulunamadı`);
  return m[0];
};
const daire = al(/<circle[^>]*\/>/, 'daire');
const kutu = al(/<rect[^>]*\/>/, 'kutu');
const isaret = al(/<path[^>]*\/>/, 'onay işareti');
const mavi = daire.match(/fill="([^"]+)"/)[1];

const res = path.join(kok, 'flutter/lid_kocu/android/app/src/main/res');
// Eski tip kare simgenin köşe yarıçapı (192 birimde), önceki simgelerden ölçüldü.
const kareKose = 42;

const sar = (ic) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 192 192">${ic}</svg>`;
const katmanlar = {
  ic_launcher: sar(`<rect width="192" height="192" rx="${kareKose}" fill="${mavi}"/>${kutu}${isaret}`),
  ic_launcher_round: sar(`${daire}${kutu}${isaret}`),
  ic_launcher_background: sar(`<rect width="192" height="192" fill="${mavi}"/>`),
  ic_launcher_foreground: sar(`${kutu}${isaret}`),
  // Renksiz: Android temalı simgede yalnızca saydamlık kullanılır. Onay işareti kutudan oyulur.
  ic_launcher_monochrome: sar(
    `<defs><mask id="m"><rect width="192" height="192" fill="#fff"/>` +
      isaret.replace(/stroke="[^"]+"/, 'stroke="#000"') +
      `</mask></defs>` +
      kutu.replace(/fill="[^"]+"/, 'fill="#ffffff"').replace('/>', ' mask="url(#m)"/>'),
  ),
  play: sar(`<rect width="192" height="192" fill="${mavi}"/>${kutu}${isaret}`),
};

// Yoğunluk → (eski simge px, uyarlanabilir katman px)
const yogunluk = { mdpi: [48, 108], hdpi: [72, 162], xhdpi: [96, 216], xxhdpi: [144, 324], xxxhdpi: [192, 432] };

(async () => {
  const tarayici = await chromium.launch();
  const sayfa = await tarayici.newPage({ deviceScaleFactor: 1 });
  const ciz = async (icerik, px, hedef) => {
    await sayfa.setViewportSize({ width: px, height: px });
    await sayfa.setContent(
      `<html><body style="margin:0;background:transparent">` +
        icerik.replace('<svg ', `<svg width="${px}" height="${px}" style="display:block" `) +
        `</body></html>`,
    );
    await sayfa.screenshot({ path: hedef, omitBackground: true, clip: { x: 0, y: 0, width: px, height: px } });
  };
  for (const [ad, [eski, uyar]] of Object.entries(yogunluk)) {
    const klasor = path.join(res, `mipmap-${ad}`);
    await ciz(katmanlar.ic_launcher, eski, path.join(klasor, 'ic_launcher.png'));
    await ciz(katmanlar.ic_launcher_round, eski, path.join(klasor, 'ic_launcher_round.png'));
    for (const k of ['ic_launcher_background', 'ic_launcher_foreground', 'ic_launcher_monochrome']) {
      await ciz(katmanlar[k], uyar, path.join(klasor, `${k}.png`));
    }
  }
  await ciz(katmanlar.play, 512, path.join(__dirname, 'lid-kocu-simge-512.png'));
  await tarayici.close();
  console.log('simge: 25 Android PNG ve tasarim/lid-kocu-simge-512.png üretildi');
})();
