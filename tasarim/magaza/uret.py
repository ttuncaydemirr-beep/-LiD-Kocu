"""LiD Koçu mağaza görselleri: ekran görüntüsü kompozisyonları (1080x1920) ve özellik grafikleri (1024x500).
Kullanım: python3 uret.py [taslak]
Ham ekranlar ham/<dil>-<ekran>.png içinde olmalı (Code'un Flutter çekimleri)."""
import pathlib, sys, base64
from playwright.sync_api import sync_playwright

KOK = pathlib.Path(__file__).parent
FONT = pathlib.Path(__file__).resolve().parents[2] / 'flutter/lid_kocu/assets/fonts'
CIKTI = KOK / 'cikti'

# Renkler: tasarim/tokens.json (Klarheit, açık tema). Sarı/altın/amber yok.
MAVI, ORKIDE, ORKIDE_YAZI, KAGIT, YAZI = '#1A47A8', '#D9A9F0', '#2A0F3A', '#F3F6FB', '#14233B'

# Başlıklar: docs/magaza-kaydi.md 6. bölüm (1, 3 ve 4. satırlar). Vurgu: [köşeli parantez] orkide şeritle işaretlenir.
EKRANLAR = ['soru', 'sinav', 'sonuc', 'ana']  # 'ana' ham çekimi yoksa atlanır
BASLIK = {
    'tr': {'soru': 'Almanca soru, [kendi dilinde]', 'sinav': '33 soru, [60 dakika]', 'sonuc': '[Yanlışlarını] tekrar çalış', 'ana': 'Ne kadar [hazırsın], gör'},
    'en': {'soru': 'German question, [your language]', 'sinav': '33 questions, [60 minutes]', 'sonuc': 'Review your [mistakes]', 'ana': 'See how [ready] you are'},
    'de': {'soru': '[Verstehen] statt auswendig lernen', 'sinav': '33 Fragen, [60 Minuten]', 'sonuc': '[Fehler] gezielt wiederholen', 'ana': 'Sieh, wie [weit] du bist'},
    'ar': {'soru': 'السؤال بالألمانية [والفهم بلغتك]', 'sinav': '33 سؤالا، [60 دقيقة]', 'sonuc': '[راجع أخطاءك] وتدرّب عليها', 'ana': 'تعرّف على [مدى استعدادك]'},
}
# Özellik grafiği: docs/magaza-kaydi.md 7. bölüm.
GRAFIK = {
    'tr': ('Almanya vatandaşlık testine [anadilinde] hazırlan', 'Sade açıklamalar, gerçek sınav biçimi'),
    'en': ('German citizenship test, [in your language]', 'Plain explanations, real exam format'),
    'de': ('Einbürgerungstest [verständlich] üben', 'Mit Erklärungen in deiner Sprache'),
    'ar': ('استعد لاختبار الجنسية الألمانية [بلغتك]', 'شروح مبسّطة وتدريب بصيغة الاختبار الحقيقي'),
}
UYARI = {'tr': 'Resmî uygulama değildir', 'en': 'Not an official app', 'de': 'Keine amtliche App', 'ar': 'تطبيق غير رسمي'}


def uri(p):
    return 'data:image/png;base64,' + base64.b64encode(pathlib.Path(p).read_bytes()).decode()


def vurgu(s):
    import re  # vurgulu kelime grubu satır sonunda bölünmesin
    s = re.sub(r'\[([^\]]+)\]', lambda m: '[' + m.group(1).replace(' ', '\u00a0') + ']', s)
    return s.replace('[', '<mark>').replace(']', '</mark>')


def fontlar():
    out = ''
    for ad, w in [('Regular', 400), ('SemiBold', 600), ('Bold', 700), ('ExtraBold', 800)]:
        b = base64.b64encode((FONT / f'Cairo-{ad}.ttf').read_bytes()).decode()
        out += f"@font-face{{font-family:Cairo;font-weight:{w};src:url(data:font/ttf;base64,{b})}}"
    return out


CSS_ORTAK = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{overflow:hidden}} body{{font-family:Cairo;color:{YAZI};background:{KAGIT};position:relative}}
mark{{background:linear-gradient(transparent 58%,{ORKIDE} 58%,{ORKIDE} 92%,transparent 92%);color:inherit;padding:0 .08em}}
.daire{{position:absolute;border-radius:50%}}
.telefon{{position:absolute;background:{YAZI};padding:18px;box-shadow:0 40px 80px rgba(20,35,59,.28)}}
.telefon img{{display:block;width:100%;height:100%;object-fit:cover;object-position:top}}"""


def ekran_html(dil, ekran, ham):
    rtl = dil == 'ar'
    return f"""<!doctype html><html lang="{dil}" dir="ltr"><head><meta charset="utf-8"><style>{fontlar()}{CSS_ORTAK}
body{{width:1080px;height:1920px}}
.ust{{position:absolute;top:120px;left:80px;right:80px;text-align:center}}
.rozet{{display:inline-flex;align-items:center;gap:14px;font-weight:700;font-size:34px;color:{MAVI};margin-bottom:28px}}
.rozet b{{background:{ORKIDE};color:{ORKIDE_YAZI};border-radius:12px;padding:0 14px;font-weight:800}}
h1{{font-weight:800;font-size:{80 if rtl else 84}px;line-height:1.28;letter-spacing:-.5px}}
.telefon{{left:205px;top:470px;width:670px;height:1410px;border-radius:64px}}
.telefon img{{border-radius:48px}}  /* ekranın tamamı görünür (1080x2340 = 634x1374) */
</style></head><body>
<div class="daire" style="width:900px;height:900px;background:{ORKIDE};opacity:.35;right:-420px;top:700px"></div>
<div class="daire" style="width:700px;height:700px;background:{MAVI};opacity:.10;left:-320px;top:1180px"></div>
<div class="ust" dir="{'rtl' if rtl else 'ltr'}"><div class="rozet" dir="ltr">LiD <b>Koçu</b></div><h1>{vurgu(BASLIK[dil][ekran])}</h1></div>
<div class="telefon"><img src="{uri(ham)}"></div>
</body></html>"""


def grafik_html(dil, ham):
    rtl = dil == 'ar'
    ana, alt = GRAFIK[dil]
    yan = 'right' if rtl else 'left'
    karsi = 'left' if rtl else 'right'
    return f"""<!doctype html><html lang="{dil}" dir="ltr"><head><meta charset="utf-8"><style>{fontlar()}{CSS_ORTAK}
body{{width:1024px;height:500px;background:{MAVI};color:#fff}}
mark{{background:none;color:{ORKIDE}}}
.metin{{position:absolute;{yan}:64px;top:0;bottom:0;width:560px;text-align:{yan};display:flex;flex-direction:column;justify-content:center}}
.rozet{{font-weight:700;font-size:30px;margin-bottom:18px}} .rozet b{{background:{ORKIDE};color:{ORKIDE_YAZI};border-radius:10px;padding:0 12px;font-weight:800}}
h1{{font-weight:800;font-size:{46 if len(ana) > 40 else 52}px;line-height:1.3}}
p{{font-size:26px;font-weight:600;margin-top:16px;opacity:.92}}
small{{font-size:20px;opacity:.85;margin-top:22px;font-weight:600}}
.telefon{{{karsi}:70px;top:46px;width:300px;height:620px;border-radius:40px;padding:10px;background:#0F1726}}
.telefon img{{border-radius:31px}}
</style></head><body>
<div class="daire" style="width:520px;height:520px;background:{ORKIDE};opacity:.30;{karsi}:-90px;top:-120px"></div>
<div class="daire" style="width:260px;height:260px;background:#fff;opacity:.06;{yan}:380px;top:330px"></div>
<div class="metin" dir="{'rtl' if rtl else 'ltr'}"><div class="rozet" dir="ltr">LiD <b>Koçu</b></div><h1>{vurgu(ana)}</h1><p>{alt}</p><small>{UYARI[dil]}</small></div>
<div class="telefon"><img src="{uri(ham)}"></div>
</body></html>"""


def uret(isler):
    CIKTI.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for ad, html, (w, h) in isler:
            s = b.new_page(viewport={'width': w, 'height': h})
            s.set_content(html, wait_until='load')
            s.evaluate('document.fonts.ready')
            s.screenshot(path=str(CIKTI / ad), type='png', omit_background=False)
            s.close()
            print(ad)
        b.close()


if __name__ == '__main__':
    taslak = 'taslak' in sys.argv
    isler = []
    for dil in (['tr', 'en', 'de', 'ar']):
        for i, e in enumerate(EKRANLAR, 1):
            ham = KOK / 'ham-cekim' / f'{dil}-{e}.png'
            if not ham.exists() and e == 'ana':
                continue
            if not ham.exists():
                ham = KOK / 'ham' / f"tr-{ {'sinav': 'ana'}.get(e, e) }.png"  # taslak: Türkçe gerçek ekran yer tutucu
            isler.append((f'{dil}-{i}-{e}.png', ekran_html(dil, e, ham), (1080, 1920)))
        g = KOK / 'ham-cekim' / f'{dil}-sinav.png'  # üstünde uygulama başlığı var
        isler.append((f'{dil}-ozellik-grafigi.png', grafik_html(dil, g if g.exists() else KOK / 'ham/tr-soru.png'), (1024, 500)))
    uret(isler)
