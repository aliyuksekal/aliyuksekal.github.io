import os, json, html
from data import UYG, YAKINDA, DURUM

OUT = os.environ.get('SITE_CIKTI', 'cikti')
SITE = 'https://matali.com.tr'
AYLAR = ['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık']
E = html.escape

def tarih(t):
    p = t.split('-')
    return (f'{int(p[2])} ' if len(p) == 3 else '') + f'{AYLAR[int(p[1])-1]} {p[0]}'

def kucuk(s):
    return s.replace('İ', 'i').replace('I', 'ı').lower()

def img(path):  # path relative to assets/img
    return f'/assets/img/{path}'

LOGO_DEFS = '<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3EF0B0"/><stop offset=".5" stop-color="#4C8DFF"/><stop offset="1" stop-color="#9B5CFF"/></linearGradient></defs>'
def logo(cls='', sw=13):
    return (f'<svg class="logo-m {cls}" viewBox="0 0 120 120" aria-hidden="true">{LOGO_DEFS}'
            f'<path d="M22 92V54a17 17 0 0 1 34 0v38M56 54a17 17 0 0 1 34 0" stroke-width="{sw}"/>'
            f'<rect class="imlec" x="82" y="64" width="16" height="28" rx="3"/></svg>')

IC = {
 'ok': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'ay': '<svg class="ay" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
 'gunes': '<svg class="gunes" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
 'ara': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
 'play': '<svg viewBox="0 0 24 24"><path fill="#3EF0B0" d="M3.6 2.3 13.5 12l-9.9 9.7c-.4-.2-.6-.6-.6-1.1V3.4c0-.5.2-.9.6-1.1z"/><path fill="#4C8DFF" d="m16.8 8.7-3.3 3.3-9.9-9.7c.2-.1.5-.1.8 0l12.4 6.4z"/><path fill="#FF6B5E" d="m16.8 15.3-12.4 6.4c-.3.1-.6.1-.8 0l9.9-9.7 3.3 3.3z"/><path fill="#F5C443" d="M20.4 10.4c.8.4.8 1.6 0 2.1l-3.6 1.9-3.3-3.3 3.3-3.3 3.6 1.9z" transform="translate(0 .7)"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>',
 'kalkan': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>',
 'dunya': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.8 3.5 5.8 3.5 9s-1 6.2-3.5 9c-2.5-2.8-3.5-5.8-3.5-9s1-6.2 3.5-9z"/></svg>',
 'ay2': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
 'tel': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>',
 'yildiz': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
}

PLAY_DEV = 'https://play.google.com/store/apps/dev?id=4665132935886923995'
EPOSTA = 'matali.truz@gmail.com'

# Arama başlıkları: insanlar uygulamanın adını bilmeden ne yaptığını arar.
ARAMA = {
    'iyiyim': 'Yakınların için “İyi misin?” uygulaması',
    'apk-atolyesi': 'Telefonda HTML’den APK ve AAB yapma',
    'kombinle': 'Kombin önerme ve dijital gardırop uygulaması',
    'orman-yevmiye': 'Orman işçisi yevmiye ve avans takibi',
    'sinav-hocasi': 'Ders kitabından soru soran çalışma uygulaması',
    'orman-kesim-ilanlari': 'Orman işi ve nakliye ilanları',
    'drop-zero': 'Kamyon ve tır yük taşıma oyunu',
    'yevmiye-defteri': 'Yevmiye, avans ve ödeme takip uygulaması',
}

def play_link(u):
    """Siteden gelen yüklemeler Play Console'da utm_source=matali-site olarak görünür."""
    return f'{u["play"]}&amp;referrer=utm_source%3Dmatali-site%26utm_medium%3Dweb%26utm_campaign%3D{u["slug"]}'

def ld(veri):
    return '<script type="application/ld+json">' + json.dumps(veri, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n'

def bas(baslik, aciklama, yol, ac=None, ogimg='/assets/img/og.png', veri=None):
    tc = '#07080C'
    stil = f' style="--ac:{ac}"' if ac else ''
    return f'''<!doctype html>
<html lang="tr" data-tema="koyu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9672960376821171" crossorigin="anonymous"></script>
<title>{E(baslik)}</title>
<meta name="description" content="{E(aciklama)}">
<link rel="canonical" href="{SITE}{yol}">
<meta name="theme-color" content="{tc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Matali Studio">
<meta property="og:title" content="{E(baslik)}">
<meta property="og:description" content="{E(aciklama)}">
<meta property="og:url" content="{SITE}{yol}">
<meta property="og:image" content="{SITE}{ogimg}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/bricolage-grotesque-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var t=localStorage.getItem('matali-tema');if(t)document.documentElement.setAttribute('data-tema',t)}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/css/site.css">
{ld(veri) if veri else ""}</head>
<body{stil}>
<a class="skip" href="#icerik">İçeriğe geç</a>
<header class="bar"><div class="wrap">
  <a class="marka" href="/" aria-label="Matali Studio ana sayfa">{logo(sw=14)}<span style="white-space:nowrap">matali <span style="font-weight:500;color:var(--mu)">studio</span></span></a>
  <button class="menu-dug" aria-label="Menü" aria-expanded="false"><span></span></button>
  <nav class="nav" aria-label="Ana menü">
    <a href="/#uygulamalar"{' aria-current="page"' if yol.startswith('/uygulama') else ''}>Uygulamalar</a>
    <a href="/surum-notlari/"{' aria-current="page"' if yol.startswith('/surum') else ''}>Sürüm notları</a>
    <a href="/#hikaye">Hikâye</a>
    <a href="/#iletisim">İletişim</a>
  </nav>
  <button class="tema-dug" aria-label="Açık / koyu tema">{IC["ay"]}{IC["gunes"]}</button>
</div></header>
<main id="icerik">
'''

def son():
    uyg_link = ''.join(f'<a href="/uygulama/{u["slug"]}/">{E(u["ad"])}</a>' for u in UYG[:6])
    giz = ''.join(f'<a href="{u["gizlilik"]}">{E(u["ad"])}</a>' for u in UYG if u['gizlilik'])[:4000]
    return f'''</main>
<footer><div class="wrap">
  <div class="alt-izgara">
    <div>
      <a class="marka" href="/">{logo(sw=14)}<span style="white-space:nowrap">matali <span style="font-weight:500;color:var(--mu)">studio</span></span></a>
      <p>Basit uygulamalar. Güçlü işler. Android için, telefonda tasarlanıp telefonda geliştirilen uygulamalar ve oyunlar.</p>
    </div>
    <div><h5>UYGULAMALAR</h5>{uyg_link}<a href="/#uygulamalar">Tümü →</a></div>
    <div><h5>GİZLİLİK</h5>{giz}</div>
    <div><h5>MATALI STUDIO</h5><a href="/surum-notlari/">Sürüm notları</a><a href="{PLAY_DEV}" rel="noopener">Google Play</a><a href="mailto:{EPOSTA}">{EPOSTA}</a><a href="{SITE}/app-ads.txt">app-ads.txt</a></div>
  </div>
  <div class="telif"><span>© 2026 Matali Studio · matali.com.tr</span><span class="mono">$ matali build --sade --güçlü --koyu-mod</span></div>
</div></footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''

def ikon_img(u, alt=True, cls=''):
    return f'<img src="{img(u["ikon"])}" alt="{E(u["ad"]) + " simgesi" if alt else ""}" width="128" height="128" loading="lazy" decoding="async">'

def durum(u):
    return f'<span class="durum {u["durum"]}">{DURUM[u["durum"]]}</span>'

def kart(u, buyuk=False):
    ara = E(kucuk(u['ad'] + ' ' + u['kat'] + ' ' + u['ozet']))
    tur = u['tur']
    if buyuk and u.get('ekran'):
        if u.get('yatay'): gorsel = f'<img class="yatay" src="{img(u["slug"])}/ekran-1.webp" alt="" loading="lazy" width="960" height="540">'
        else: gorsel = ''.join(f'<img src="{img(u["slug"])}/ekran-{i}.webp" alt="" loading="lazy" width="540" height="960">' for i in (1, min(2, u['ekran'])))
        return f'''<article class="kart buyuk bel" style="--ac:{u["ac"]}" data-tur="{tur}" data-ara="{ara}">
  <div class="metin">
    <div class="kart-ust"><div class="ikon">{ikon_img(u)}</div><div><h3>{E(u["ad"])}</h3><div class="kat">{E(u["kat"])}</div></div></div>
    <p>{E(u["ozet"])}</p>
    <div class="kart-alt">{durum(u)}<span class="ok-ic">{IC["ok"]}</span></div>
  </div>
  <div class="gorsel">{gorsel}</div>
  <a class="ort" href="/uygulama/{u["slug"]}/" aria-label="{E(u["ad"])} sayfası"></a>
</article>'''
    return f'''<article class="kart bel" style="--ac:{u["ac"]}" data-tur="{tur}" data-ara="{ara}">
  <div class="kart-ust"><div class="ikon">{ikon_img(u)}</div><div><h3>{E(u["ad"])}</h3><div class="kat">{E(u["kat"])}</div></div></div>
  <p>{E(u["ozet"])}</p>
  <div class="kart-alt">{durum(u)}<span class="ok-ic">{IC["ok"]}</span></div>
  <a class="ort" href="/uygulama/{u["slug"]}/" aria-label="{E(u["ad"])} sayfası"></a>
</article>'''

def kart_yakinda(y):
    ara = E(kucuk(y['ad'] + ' ' + y['kat'] + ' ' + y['ozet']))
    return f'''<article class="kart bel" style="--ac:{y["ac"]}" data-tur="yakinda" data-ara="{ara}">
  <div class="kart-ust"><div class="ikon">{ikon_img(y)}</div><div><h3>{E(y["ad"])}</h3><div class="kat">{E(y["kat"])}</div></div></div>
  <p>{E(y["ozet"])}</p>
  <div class="kart-alt"><span class="durum yakinda">Yakında</span></div>
</article>'''

def fikir_kart():
    genis = ' genis' if len(UYG) % 2 == 0 else ''
    return f'''<article class="kart fikir{genis} bel" style="--ac:var(--violet)" data-tur="uygulama oyun" data-ara="fikir öneri">
  <div class="arti">+</div><h3>Sıradaki senin fikrin olabilir.</h3>
  <p>Bir derdin var ve uygulaması yok mu? Yaz, birlikte düşünelim.</p>
  <div class="kart-alt"><span class="durum yakinda">{EPOSTA}</span><span class="ok-ic">{IC["ok"]}</span></div>
  <a class="ort" href="mailto:{EPOSTA}?subject=Uygulama%20fikri" aria-label="Uygulama fikri gönder"></a>
</article>'''

def tum_notlar():
    L = []
    for u in UYG:
        for (t, v, b, mad) in u['notlar']:
            L.append((t, u, v, b, mad))
    L.sort(key=lambda x: x[0], reverse=True)
    return L

ETK = {'yeni': 'Yeni', 'iyi': 'İyileşti', 'duz': 'Düzeltildi'}
def not_html(t, u, v, b, mad, uyg_goster=True):
    li = ''.join(f'<li><em class="{k}">{ETK[k]}</em>{E(m)}</li>' for k, m in mad)
    ust = (f'<a class="not-uyg" href="/uygulama/{u["slug"]}/"><img src="{img(u["ikon"])}" alt="" loading="lazy" width="30" height="30"><b>{E(u["ad"])}</b></a>' if uyg_goster else '')
    sv = f'<span class="not-surum">v{E(v)}</span>' if v else ''
    return f'''<article class="not bel" style="--ac:{u["ac"]}" data-tur="{u["slug"]}" data-ara="">
  <div class="not-sol"><time class="not-tarih" datetime="{t}">{tarih(t)}</time>{sv}</div>
  <div>{ust}<h4>{E(b)}</h4><ul>{li}</ul></div>
</article>'''

# ---------------- ANA SAYFA ----------------
def ana():
    n_uyg = len([u for u in UYG if u['tur'] == 'uygulama'])
    n_oyun = len([u for u in UYG if u['tur'] == 'oyun'])
    n_dil = len({d.strip() for u in UYG for d in u['diller'].split('·')} - {'ЎЗ'})   # ЎЗ = Özbekçe Kiril, ayrı dil sayılmaz
    toplam_not = sum(len(u['notlar']) for u in UYG)
    term = json.dumps([
        {'k': 'matali build --sade --güçlü --koyu-mod', 'c': [f'{len(UYG)} uygulama Google Play’de', 'koyu mod: her ekranda açık', 'imza: Google Play hazır']},
        {'k': 'matali diller --listele', 'c': ['TR · EN · RU · UZ', 'ZH · KO · HI · AR', 'ID · MS · UR · BN · DE · FR']},
        {'k': 'matali gizlilik --kontrol', 'c': ['gereksiz izin: yok', 'veriler: önce telefonunda']},
    ], ensure_ascii=False)
    by = {u['slug']: u for u in UYG}
    global TEL
    tercih = [('sinav-hocasi', 2), ('iyiyim', 2), ('apk-atolyesi', 1)]
    TEL = [f'{s}/ekran-{n}.webp' for s, n in tercih if s in by and by[s].get('ekran', 0) >= n]
    for u in UYG:
        if len(TEL) >= 3: break
        if u.get('ekran') and f"{u['slug']}/ekran-1.webp" not in TEL: TEL.append(f"{u['slug']}/ekran-1.webp")
    while len(TEL) < 3: TEL.append(TEL[-1] if TEL else UYG[0]['ikon'])
    sira = [u['slug'] for u in UYG]
    buyukler = set(sira)
    kartlar = ''.join(kart(by[s], s in buyukler) for s in sira) + ''.join(kart_yakinda(y) for y in YAKINDA) + fikir_kart()
    serit_ogeler = ''.join(f'<a href="/uygulama/{u["slug"]}/" aria-label="{E(u["ad"])}" tabindex="-1">{ikon_img(u, False)}</a>' for u in UYG)
    notlar = ''.join(not_html(*n) for n in tum_notlar()[:5])
    sayim = {'hepsi': len(UYG) + len(YAKINDA), 'uygulama': n_uyg, 'oyun': n_oyun, 'yakinda': len(YAKINDA)}
    h = bas('Matali Studio — Yevmiye takibi, kombin, ders çalışma uygulamaları', 'Yevmiye ve avans takibi, kombin önerisi, ders çalışma, APK yapma ve daha fazlası: Google Play’de sade, koyu modlu Matali Studio Android uygulamaları.', '/', veri={
        '@context': 'https://schema.org', '@type': 'Organization', 'name': 'Matali Studio', 'url': SITE + '/', 'logo': SITE + '/assets/img/apple-touch-icon.png', 'email': EPOSTA, 'sameAs': [PLAY_DEV]})
    h += f'''
<section class="hero"><div class="izgara"></div><div class="wrap hero-ic">
  <div>
    <span class="rozet bel"><i></i> {len(UYG)} uygulama · Google Play’de</span>
    <h1 class="dev bel"><span class="s">Basit uygulamalar.</span><span class="s grad-tx">Güçlü işler.</span></h1>
    <p class="alt-baslik bel">Gündelik dertlere sade çözümler: annenin iyi olup olmadığını bilmekten ormandaki yevmiyeyi tutmaya kadar. Hepsi Google Play’de, hepsi koyu modlu, hepsi telefonda yapıldı.</p>
    <div class="eylemler bel">
      <a class="dug dug-ana" href="#uygulamalar">Uygulamaları keşfet {IC["ok"]}</a>
      <a class="dug dug-cer" href="/surum-notlari/">Sürüm notları</a>
    </div>
    <div class="terminal bel" aria-hidden="true"><div class="terminal-ust"><i></i><i></i><i></i><span>~/matali</span></div><pre data-terminal='{E(term)}'><span class="p">$</span> <span class="cur"></span></pre></div>
  </div>
  <div class="telefonlar bel" aria-hidden="true">
    <div class="tel t1"><img src="{img(TEL[0])}" alt="" width="540" height="960"></div>
    <div class="tel t2"><img src="{img(TEL[1])}" alt="" width="540" height="960"></div>
    <div class="tel t3"><img src="{img(TEL[2])}" alt="" width="540" height="960"></div>
  </div>
</div>
<div class="wrap"><div class="sayilar bel">
  <div class="sayi"><b data-say="{len(UYG)}">{len(UYG)}</b><span>uygulama Google Play’de</span></div>
  <div class="sayi"><b data-say="{n_dil}">{n_dil}</b><span>farklı dil</span></div>
  <div class="sayi"><b data-say="{toplam_not}">{toplam_not}</b><span>sürüm notu</span></div>
  <div class="sayi"><b data-say="100" data-ek="%">%100</b><span>koyu mod desteği</span></div>
</div></div>
<div class="serit" aria-hidden="true"><div class="serit-ic">{serit_ogeler}{serit_ogeler}</div></div>
</section>

<section id="uygulamalar"><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">01 — UYGULAMALAR</p><h2>Her biri bir derde <span class="grad-tx">çare.</span></h2></div><p>Hepsi Google Play’de. Bir uygulamaya dokun; özelliklerini, ekranlarını ve sürüm geçmişini gör.</p></div>
  <div class="izgara-uyg">{kartlar}</div>
  <p class="bos gizli" data-bos>Aradığın uygulama bulunamadı. Belki de bir sonraki uygulamamız odur: <a class="grad-tx" href="mailto:{EPOSTA}">fikrini yaz</a>.</p>
</div></section>

<section id="hikaye"><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">02 — HİKÂYE</p><h2>Bilgisayar yok. <span class="grad-tx">Bahane de yok.</span></h2></div></div>
  <div class="hikaye">
    <div class="hikaye-kart koyu bel">
      <p class="alinti">“Gündüz ormanda, akşam telefonda. Bu uygulamaların hepsi tek bir telefonla yapıldı.”</p>
      <p>Matali Studio, bir kesimcinin kendi derdine çözüm aramasıyla başladı: ekibin yevmiyesini tutacak sade bir defter. Sonra sorular büyüdü. Yalnız yaşayan annem iyi mi? Çocuk kendi kitabından nasıl çalışır? Bilgisayarı olmayan biri nasıl uygulama yapar?</p>
      <p>Her soru bir uygulamaya dönüştü. Hepsi bir telefonda tasarlandı, telefonda derlendi, telefonda denendi.</p>
      <div class="imza">{logo(sw=14)}<div>Matali Studio<small>Bağımsız Android geliştiricisi</small></div></div>
    </div>
    <div class="hikaye-kart bel">
      <p class="ust-etiket">NASIL ÇALIŞIYORUM</p>
      <div class="akis">
        <div><b>01</b><span><strong>Gerçek bir dertten başla</strong>Uygulama fikri bir ihtiyaçtan doğar; benzerinin yüzlercesi varsa yapılmaz.</span></div>
        <div><b>02</b><span><strong>Sade tut, güçlü yap</strong>İlk açılışta anlaşılır; derine indikçe profesyonel bir araç gibi çalışır.</span></div>
        <div><b>03</b><span><strong>Gerçek telefonda dene</strong>Her sürüm önce kendi telefonumda, sonra kapalı testte kullanılır.</span></div>
        <div><b>04</b><span><strong>Dinle ve güncelle</strong>Kullanıcı ne derse sürüm notlarına bir satır daha eklenir.</span></div>
      </div>
    </div>
  </div>
</div></section>

<section id="ilkeler"><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">03 — İLKELER</p><h2>Her uygulamada <span class="grad-tx">aynı söz.</span></h2></div><p>Hangi Matali Studio uygulamasını açarsan aç, bunlar hep orada.</p></div>
  <div class="bento">
    <div class="b1 bel"><div class="sim">{IC["ay2"]}</div><h3>Koyu mod, istisnasız</h3><p>Her uygulamada, her ekranda. İstersen açık tema, bazılarında simsiyah AMOLED.</p><div class="mod-onizle"><i class="m1"></i><i class="m2"></i><i class="m3"></i></div></div>
    <div class="b2 bel"><div class="sim">{IC["dunya"]}</div><h3>Herkesin kendi dilinde</h3><p>Türkçe ile başlar, dünyaya açılır. Sağdan sola diller dahil.</p><div class="diller"><span>Türkçe</span><span>English</span><span>Русский</span><span>Oʻzbekcha</span><span>中文</span><span>한국어</span><span>العربية</span><span>हिन्दी</span><span>Indonesia</span><span>Melayu</span><span>اردو</span><span>বাংলা</span><span>Deutsch</span><span>Français</span></div></div>
    <div class="b3 bel"><div class="sim">{IC["kalkan"]}</div><h3>Önce gizlilik</h3><p>Veriler mümkün olduğunca telefonunda kalır. Gereksiz izin istenmez, her uygulamanın açık bir gizlilik politikası vardır.</p></div>
    <div class="b4 bel"><div class="sim">{IC["tel"]}</div><h3>Yaşlı dostu</h3><p>Büyük düğmeler, sesli okuma, ana ekran widget’ları. Teknolojiyle arası iyi olmayanlar da rahat kullanır.</p></div>
    <div class="b5 bel"><div class="sim">{IC["yildiz"]}</div><h3>Adil fiyat</h3><p>Asıl işi gören özellikler ücretsiz. Pro ise gerçekten fark yaratan şeyler için; boğan reklam yok.</p></div>
  </div>
</div></section>

<section id="surumler"><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">04 — SÜRÜM NOTLARI</p><h2>Durmadan <span class="grad-tx">gelişiyor.</span></h2></div><a class="dug dug-cer" href="/surum-notlari/">Tüm sürüm notları {IC["ok"]}</a></div>
  <div class="zaman">{notlar}</div>
</div></section>

<section id="iletisim"><div class="wrap"><div class="cta bel">
  <p class="ust-etiket" style="justify-content:center">05 — İLETİŞİM</p>
  <h2>Bir fikrin, bir hatan, <span class="grad-tx">bir sorun mu var?</span></h2>
  <p>Her e-postayı ben okurum. Hata bildirimleri ve öneriler bir sonraki sürüme girer.</p>
  <a class="eposta" href="mailto:{EPOSTA}">{IC["mail"].replace("<svg ", "<svg width=26 height=26 ")}{EPOSTA}</a>
  <div class="eylemler"><a class="dug dug-play" href="{PLAY_DEV}" rel="noopener">{IC["play"]}<span><small>Hepsi</small><b>Google Play’de</b></span></a></div>
</div></div></section>
'''
    h += son()
    return h

# ---------------- UYGULAMA SAYFASI ----------------
def uyg_sayfa(u):
    by_i = UYG.index(u)
    kapak = ''
    if u.get('kapak'):
        kapak = f'<div class="kapak bel"><img src="{img(u["kapak"])}" alt="{E(u["ad"])} tanıtım görseli" width="1024" height="500"></div>'
    else:
        kapak = f'<div class="kapak uretilen bel" aria-hidden="true"><div class="buyuk-ikon">{ikon_img(u, False)}</div><div class="yazi">{E(u["slogan"].split(".")[0])}.</div></div>'
    ekr = ''
    if u.get('ekran'):
        btn = ''.join(f'<button data-buyuk="{img(u["slug"])}/ekran-{i}.webp" aria-label="Ekran {i} büyüt"><img src="{img(u["slug"])}/ekran-{i}.webp" alt="{E(u["ad"])} ekran görüntüsü {i}" loading="lazy" width="540" height="960"></button>' for i in range(1, u['ekran'] + 1))
        ekr = f'''<section style="padding-top:20px"><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">EKRANLAR</p><h2>Yakından bak.</h2></div><p>Büyütmek için bir ekrana dokun.</p></div>
  <div class="ekranlar">{btn}</div></div></section>
<div class="isik" role="dialog" aria-label="Ekran görüntüsü"><button class="kapat" aria-label="Kapat">✕</button><button class="onc" aria-label="Önceki">‹</button><img alt=""><button class="snr" aria-label="Sonraki">›</button></div>'''
    oz = ''.join(f'<div class="ozellik bel"><span class="no">{i:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(u['ozellik'], 1))
    notlar = ''.join(not_html(t, u, v, b, m, False) for (t, v, b, m) in sorted(u['notlar'], key=lambda x: x[0], reverse=True))
    son_not = max(u['notlar'], key=lambda x: x[0])
    ilk_hucre = (f'<div><small>Son sürüm</small><b>v{E(son_not[1])}</b></div>' if son_not[1] else f'<div><small>Güncelleme sayısı</small><b>{len(u["notlar"])}</b></div>')
    diger = ''.join(f'<a href="/uygulama/{o["slug"]}/">{ikon_img(o, False)}<div><b>{E(o["ad"])}</b><span>{E(o["kat"])}</span></div></a>' for o in (UYG[(by_i + k) % len(UYG)] for k in range(1, 5)))
    giz = f'<a class="dug dug-cer" href="{u["gizlilik"]}">Gizlilik politikası</a>' if u['gizlilik'] else ''
    ara = ARAMA.get(u['slug'])
    yol = f'/uygulama/{u["slug"]}/'
    h = bas(f'{u["ad"]}: {ara} | Matali Studio' if ara else f'{u["ad"]} — Matali Studio', f'{u["ad"]}: {u["ozet"]}', yol, ac=u['ac'], veri={
        '@context': 'https://schema.org', '@type': 'MobileApplication', 'name': u['ad'], 'description': u['ozet'], 'operatingSystem': 'Android',
        'applicationCategory': 'GameApplication' if u['tur'] == 'oyun' else 'MobileApplication', 'url': SITE + yol, 'installUrl': u['play'],
        'image': SITE + img(u['ikon']), 'author': {'@type': 'Organization', 'name': 'Matali Studio', 'url': SITE + '/'}})
    h += f'''
<section class="u-hero"><div class="wrap">
  <nav class="kirinti" aria-label="Konum"><a href="/">matali</a><span>/</span><a href="/#uygulamalar">Uygulamalar</a><span>/</span><span>{E(u["ad"])}</span></nav>
  <div class="u-bas">
    <div class="u-ikon bel">{ikon_img(u)}</div>
    <div class="bel">
      <div class="etiketler">{durum(u)}<span class="kat">{E(u["kat"])}</span></div>
      <h1>{E(u["ad"])}</h1>
      <p class="slogan">{E(u["slogan"])}</p>
    </div>
  </div>
  <div class="u-eylem bel">
    <a class="dug dug-play" href="{play_link(u)}" rel="noopener">{IC["play"]}<span><small>Hemen indir</small><b>Google Play</b></span></a>
    <a class="dug dug-cer" href="#surum-notlari">Sürüm notları</a>
    {giz}
  </div>
  <div class="u-bilgi bel">
    <div><small>Son güncelleme</small><b>{tarih(u["guncel"])}</b></div>
    <div><small>İndirme</small><b>{u["indirme"]}</b></div>
    <div><small>Diller</small><b>{len(u["diller"].split("·"))} dil</b></div>
    <div><small>Tema</small><b>Açık · Koyu</b></div>
  </div>
</div></section>
<section style="padding-top:10px"><div class="wrap">{kapak}</div></section>
<section style="padding-top:20px"><div class="wrap">
  <p class="ust-etiket">NEDİR?</p>
  <p class="aciklama bel">{u["aciklama"]}</p>
  <p class="mono" style="color:var(--mu2);font-size:13.5px;margin-top:22px">{E(u["diller"])}</p>
</div></section>
{ekr}
<section><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">ÖZELLİKLER</p><h2>Neler yapabilir?</h2></div></div>
  <div class="ozellikler">{oz}</div>
</div></section>
<section id="surum-notlari"><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">SÜRÜM NOTLARI</p><h2>{E(u["ad"])} nasıl gelişti?</h2></div><a class="dug dug-cer" href="/surum-notlari/">Tüm uygulamalar {IC["ok"]}</a></div>
  <div class="zaman">{notlar}</div>
</div></section>
<section><div class="wrap">
  <div class="bolum-bas"><div><p class="ust-etiket">DİĞER UYGULAMALAR</p><h2>Bunlara da göz at.</h2></div></div>
  <div class="diger">{diger}</div>
</div></section>
'''
    h += son()
    return h

# ---------------- SÜRÜM NOTLARI ----------------
def surum_sayfa():
    cipler = '<button class="cip" data-deger="hepsi" aria-pressed="true">Tümü</button>' + ''.join(f'<button class="cip" data-deger="{u["slug"]}" aria-pressed="false">{E(u["ad"])}</button>' for u in UYG)
    notlar = ''.join(not_html(*n) for n in tum_notlar())
    h = bas('Sürüm notları — Matali Studio', 'Matali Studio uygulamalarının tüm sürüm notları: yeni özellikler, iyileştirmeler ve düzeltmeler.', '/surum-notlari/')
    h += f'''
<section class="s-bas"><div class="wrap">
  <p class="ust-etiket">SÜRÜM NOTLARI</p>
  <h1>Ne <span class="grad-tx">değişti?</span></h1>
  <p>Tüm uygulamalardaki yenilikler, iyileştirmeler ve düzeltmeler; en yeniden en eskiye.</p>
</div></section>
<section style="padding-top:20px"><div class="wrap">
  <div class="filtre" data-filtre role="toolbar" aria-label="Uygulamaya göre filtrele">{cipler}</div>
  <div class="zaman">{notlar}</div>
  <p class="bos gizli" data-bos>Bu uygulama için not yok.</p>
</div></section>
'''
    h += son()
    return h

def yaz(yol, icerik):
    p = os.path.join(OUT, yol.strip('/'), 'index.html') if not yol.endswith('.html') else os.path.join(OUT, yol.strip('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(icerik)

yaz('/', ana())
yaz('/surum-notlari/', surum_sayfa())
for u in UYG:
    yaz(f'/uygulama/{u["slug"]}/', uyg_sayfa(u))

# 404
h = bas('Sayfa bulunamadı — Matali Studio', 'Aradığın sayfa bulunamadı.', '/404.html')
h += f'''<section class="s-bas" style="padding:110px 0;text-align:center"><div class="wrap">
<p class="mono" style="color:var(--mint)">$ matali bul --sayfa<br><span style="color:var(--coral)">✗ 404: böyle bir sayfa yok</span></p>
<h1>Kaybolmuş <span class="grad-tx">gibisin.</span></h1><p style="margin:0 auto 30px">Belki taşındı, belki hiç yoktu. Ana sayfadan yeniden başlayalım.</p>
<a class="dug dug-ana" href="/">Ana sayfaya dön {IC["ok"]}</a></div></section>'''
h += son()
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(h)

# favicon
fav = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="#0B0D13"/>{LOGO_DEFS}<path d="M22 92V54a17 17 0 0 1 34 0v38M56 54a17 17 0 0 1 34 0" fill="none" stroke="url(#lg)" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><rect x="82" y="64" width="16" height="28" rx="3" fill="#FF6B5E"/></svg>'
open(os.path.join(OUT, 'favicon.svg'), 'w').write(fav)
# sitemap + robots
urls = ['/', '/surum-notlari/'] + [f'/uygulama/{u["slug"]}/' for u in UYG]
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{x}</loc></url>' for x in urls) + '</urlset>\n')
GOOGLE_SATIR = 'google.com, pub-9672960376821171, DIRECT, f08c47fec0942fa0\n'
open(os.path.join(OUT, 'ads.txt'), 'w').write(GOOGLE_SATIR)
# Uygulama reklamları: AdMob + aracılık ağları (site/app_ads_*.txt, her ağın panelinden kopyalandı).
import glob as _glob
_gor, _ag = set(), []
for _f in sorted(_glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app_ads_*.txt'))):
    for _l in open(_f, encoding='utf-8').read().splitlines():
        _l = _l.strip()
        _k = ','.join(x.strip().lower() for x in _l.split(',')[:3])
        if _l and not _l.startswith('#') and _k not in _gor:
            _gor.add(_k); _ag.append(_l)
open(os.path.join(OUT, 'app-ads.txt'), 'w').write('OWNERDOMAIN=matali.com.tr\n' + GOOGLE_SATIR + '\n'.join(_ag) + '\n')
open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write(
    '# Matali Studio\n\n> Bağımsız geliştirici Matali Studio’nun Android uygulamaları. Hepsi Google Play’de.\n\n## Uygulamalar\n\n'
    + ''.join(f'- [{u["ad"]}]({SITE}/uygulama/{u["slug"]}/): {u["ozet"]}\n' for u in UYG)
    + f'\n## İletişim\n\n- {EPOSTA}\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
print('derlendi:', len(urls), 'sayfa')
