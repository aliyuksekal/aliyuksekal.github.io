#!/usr/bin/env python3
"""matali.com.tr sitesini Google Play'den güncel bilgilerle oluşturur.

Her çalıştırmada:
  1. Play'deki geliştirici sayfasından uygulama listesini okur (yeni uygulama da kendiliğinden gelir).
  2. Her uygulamanın Play sayfasından simge, ekran görüntüleri, tanıtım görseli, "Yenilikler",
     güncelleme tarihi, indirme sayısı ve açıklamayı alır.
  3. "Yenilikler" değiştiyse sürüm notlarına (notlar.json) yeni bir not ekler.
  4. veri.json'daki elle yazılmış metinlerle (slogan, özellikler…) birleştirip siteyi `cikti/` klasörüne üretir.
Play'e ulaşılamazsa son başarılı okumayı (play.json) kullanır; site asla boş kalmaz.
"""
import html, io, json, os, re, shutil, sys, time, types, urllib.request
from datetime import date
from PIL import Image

KOK = os.path.dirname(os.path.abspath(__file__))
CIKTI = os.path.join(KOK, 'cikti')
GELISTIRICI = 'https://play.google.com/store/apps/dev?id=4665132935886923995'
AYLAR = {'Oca': 1, 'Şub': 2, 'Mar': 3, 'Nis': 4, 'May': 5, 'Haz': 6, 'Tem': 7, 'Ağu': 8, 'Eyl': 9, 'Eki': 10, 'Kas': 11, 'Ara': 12}
OYUN = re.compile(r'/store/apps/category/GAME')
UA = 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Mobile Safari/537.36'


def oku(yol, var=None):
    p = os.path.join(KOK, yol)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else var


def yaz(yol, veri):
    json.dump(veri, open(os.path.join(KOK, yol), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def getir(url, ikili=False, deneme=3):
    for i in range(deneme):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'tr-TR,tr;q=0.9'}), timeout=40)
            b = r.read()
            return b if ikili else b.decode('utf-8', 'replace')
        except Exception as e:
            print(f'  ! {url[:80]} ({e}); tekrar {i + 1}', file=sys.stderr)
            time.sleep(4 * (i + 1))
    raise RuntimeError('ulaşılamadı: ' + url)


def metin(h):
    h = re.sub(r'<br\s*/?>', '\n', h)
    return html.unescape(re.sub(r'<[^>]+>', '', h)).strip()


def tarih_cevir(t):
    m = re.match(r'(\d{1,2})\s+(\S+?)\.?\s+(\d{4})', t or '')
    if not m: return None
    ay = AYLAR.get(m.group(2)[:3])
    return f'{int(m.group(3)):04d}-{ay:02d}-{int(m.group(1)):02d}' if ay else None


def play_sayfasi(pk):
    s = getir(f'https://play.google.com/store/apps/details?id={pk}&hl=tr&gl=TR')
    resimler = re.findall(r'<img[^>]+src="(https://play-lh\.googleusercontent\.com/[^"=]+)=[^"]*"[^>]*alt="([^"]*)"', s)
    ikon = next((u for u, a in resimler if a == 'Simge resmi'), None)
    ekran = []
    for u, a in resimler:
        if 'ekran görüntüsü' in a and u not in ekran: ekran.append(u)
    baslik = re.search(r'<h1[^>]*>\s*<span[^>]*>([^<]+)</span>', s)
    yen = ''
    i = s.find('Yenilikler')
    if i > 0:
        blok = s[i:i + 4000]
        m = re.search(r'itemprop="description"[^>]*>(.*?)</div>', blok, re.S)
        yen = metin(m.group(1)) if m else ''
    acik = re.search(r'data-g-id="description"[^>]*>(.*?)</div>', s, re.S)
    kisa = re.search(r'<meta name="description" content="([^"]*)"', s)
    guncel = re.search(r'Güncellenme tarihi</div><div[^>]*>([^<]+)', s)
    indirme = re.search(r'>([\d.,]+\s*(?:B|Mn|bin)?\+?)</div><div[^>]*>İndirme', s)
    kat = re.search(r'href="/store/apps/category/([A-Z_]+)"\s+aria-label="([^"]+)"', s)
    if not ikon: raise RuntimeError('simge bulunamadı: ' + pk)
    return {
        'ad': html.unescape(baslik.group(1)).strip() if baslik else pk,
        'ikon': ikon, 'ekran': ekran[:12],
        'yenilikler': yen, 'aciklama': metin(acik.group(1)) if acik else '',
        'kisa': html.unescape(kisa.group(1)).strip() if kisa else '',
        'guncel': tarih_cevir(guncel.group(1)) if guncel else None,
        'indirme': indirme.group(1).replace(' ', '') if indirme else '',
        'kategori': kat.group(2).strip() if kat else 'Uygulama',
        'oyun': bool(kat and kat.group(1).startswith('GAME')),
    }


def play_oku(onceki):
    s = getir(GELISTIRICI + '&hl=tr&gl=TR')
    paketler = []
    for p in re.findall(r'details\?id=([a-zA-Z0-9_.]+)', s):
        if p not in paketler: paketler.append(p)
    if not paketler: raise RuntimeError('geliştirici sayfasında uygulama yok')
    sonuc = {}
    for pk in paketler:
        try:
            sonuc[pk] = play_sayfasi(pk); print(f'  ✓ {pk}: {len(sonuc[pk]["ekran"])} görsel, {sonuc[pk]["guncel"]}')
        except Exception as e:
            print(f'  ! {pk}: {e}', file=sys.stderr)
            if pk in onceki: sonuc[pk] = onceki[pk]
    return sonuc


def slug_yap(ad):
    t = ad.lower().translate(str.maketrans('çğıöşüâî', 'cgiosuai'))
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:40] or 'uygulama'


def renk(png):
    im = Image.open(io.BytesIO(png)).convert('RGB').resize((32, 32))
    veri_ = list(im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata())
    px = [p for p in veri_ if 60 < sum(p) < 700 and max(p) - min(p) > 40] or veri_
    r, g, b = (sum(c[i] for c in px) // len(px) for i in range(3))
    return f'#{r:02x}{g:02x}{b:02x}'


def tur_bul(m):
    k = m.lower()
    if any(x in k for x in ('düzelt', 'hata', 'gideril', 'çökme', 'sorun')): return 'duz'
    if 'iyileş' in k or 'daha hızlı' in k or 'artık' in k: return 'iyi'
    return 'yeni'


def notu_isle(notlar, pk, p, eski=None):
    if eski and (eski.get('yenilikler') or '') == (p.get('yenilikler') or ''): return False   # Play'deki metin değişmedi
    satirlar = [re.sub(r'^[\s•\-–*✓✔·]+', '', x).strip() for x in (p.get('yenilikler') or '').split('\n')]
    satirlar = [re.sub(r'^(Yeni|New)\s*:\s*', '', x) for x in satirlar if len(x) > 2][:8]
    if not satirlar or not p.get('guncel'): return False
    liste = notlar.setdefault(pk, [])
    son = liste[0] if liste else None
    if son and (son[0] == p['guncel'] or [m for _, m in son[3]] == satirlar): return False
    ilk = re.split(r'[:;.!(]', satirlar[0])[0].strip()
    baslik = ilk if 3 <= len(ilk) <= 44 else ' '.join(ilk.split()[:5])
    turler = [tur_bul(m) for m in satirlar]
    if turler[0] == 'duz': baslik = 'Düzeltmeler ve yenilikler' if 'yeni' in turler else 'Hata düzeltmeleri'
    liste.insert(0, [p['guncel'], '', baslik, [[tur_bul(m), m] for m in satirlar]])
    return True


DIL_KOD = [('türkçe', 'TR'), ('ingilizce', 'EN'), ('rusça', 'RU'), ('özbekçe', 'UZ'), ('kiril', 'ЎЗ'), ('çince', 'ZH'), ('korece', 'KO'),
           ('hintçe', 'HI'), ('arapça', 'AR'), ('endonezce', 'ID'), ('malayca', 'MS'), ('urduca', 'UR'), ('bengalce', 'BN'), ('almanca', 'DE'),
           ('fransızca', 'FR'), ('ispanyolca', 'ES'), ('portekizce', 'PT'), ('italyanca', 'IT'), ('japonca', 'JA'), ('farsça', 'FA')]


def dil_bul(metin):
    """Play açıklamasında dillerin sayıldığı satırdan dil kodlarını çıkarır; yoksa yalnız Türkçe."""
    en = []
    for satir in metin.split('\n'):
        k = satir.replace('İ', 'i').replace('I', 'ı').lower()
        kod = [c for ad, c in DIL_KOD if ad in k]
        if len(kod) > len(en): en = kod
    return ' · '.join(en if len(en) > 1 else ['TR'])


def otomatik_veri(pk, p, ikon_png):
    """Play'e yeni eklenen uygulama: metinler Play'den gelir."""
    madde = []
    for x in p.get('aciklama', '').split('\n'):
        x = x.strip()
        if re.match(r'^[•\-–*✓✔▶►]', x) or re.match(r'^[^\w\s]{1,2}\s', x):
            x = re.sub(r'^[^\wÇĞİÖŞÜçğıöşü]+', '', x).strip()
            if ':' in x and len(x.split(':', 1)[0]) <= 40: a, b = x.split(':', 1)
            else: a, b = x[:40], x
            madde.append([a.strip(), b.strip()])
    paragraflar = [x.strip() for x in p.get('aciklama', '').split('\n\n') if x.strip()]
    return {'slug': slug_yap(p['ad']), 'ad': p['ad'], 'kat': p['kategori'], 'tur': 'oyun' if p.get('oyun') else 'uygulama',
            'ac': renk(ikon_png), 'slogan': p.get('kisa') or p['ad'], 'ozet': (p.get('kisa') or (paragraflar[0].split('. ')[0] if paragraflar else ''))[:160],
            'aciklama': html.escape(paragraflar[0] if paragraflar else p.get('kisa', '')), 'ozellik': madde[:6],
            'diller': dil_bul(p.get('aciklama', '')), 'gizlilik': ''}


def webp(png, hedef, w, q=82):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    im.save(hedef, 'WEBP', quality=q, method=6)
    return im.size


def main():
    veri = oku('veri.json'); notlar = oku('notlar.json', {}); onceki = oku('play.json', {})
    try:
        play = play_oku(onceki)
    except Exception as e:
        print('! Play okunamadı, son kayıt kullanılıyor:', e, file=sys.stderr); play = onceki
    if not play: sys.exit('Play bilgisi yok, site üretilmedi.')

    shutil.rmtree(CIKTI, ignore_errors=True)
    shutil.copytree(os.path.join(KOK, 'sablon'), CIKTI)
    sira = [pk for pk in veri['sira'] if pk in play] + [pk for pk in play if pk not in veri['sira']]
    UYG = []
    for pk in sira:
        p = play[pk]
        ikon_png = getir(p['ikon'] + '=s512', ikili=True)
        v = veri['uygulamalar'].get(pk)
        if not v:
            v = otomatik_veri(pk, p, ikon_png); veri['uygulamalar'][pk] = v; veri['sira'].append(pk)
            print('  + yeni uygulama siteye eklendi:', p['ad'])
        u = dict(v, durum='yayinda', play=f'https://play.google.com/store/apps/details?id={pk}',
                 indirme=p.get('indirme') or '—', guncel=p.get('guncel') or date.today().isoformat(), ikon=f'{v["slug"]}/icon.webp')
        u['ozellik'] = [tuple(x) for x in v.get('ozellik', [])]
        webp(ikon_png, os.path.join(CIKTI, 'assets/img', v['slug'], 'icon.webp'), 256, 90)
        n = 0; u.pop('kapak', None)
        for url in p.get('ekran', []):
            try: png = getir(url + '=w1080', ikili=True)
            except Exception: continue
            w, h = Image.open(io.BytesIO(png)).size
            if w > h:   # yatay = tanıtım görseli
                if 'kapak' not in u: webp(png, os.path.join(CIKTI, 'assets/img', v['slug'], 'kapak.webp'), 1024, 84); u['kapak'] = f'{v["slug"]}/kapak.webp'
            elif n < 8:
                n += 1; webp(png, os.path.join(CIKTI, 'assets/img', v['slug'], f'ekran-{n}.webp'), 540, 80)
        if n == 0:   # oyun gibi yatay görselli uygulama: tanıtım dışındaki yatay görseller ekran olur
            for url in p.get('ekran', [])[1:9]:
                try: png = getir(url + '=w1280', ikili=True)
                except Exception: continue
                w, h = Image.open(io.BytesIO(png)).size
                if w > h: n += 1; webp(png, os.path.join(CIKTI, 'assets/img', v['slug'], f'ekran-{n}.webp'), 960, 80)
            u['yatay'] = n > 0
        u['ekran'] = n
        if notu_isle(notlar, pk, p, onceki.get(pk)): print('  + yeni sürüm notu:', v['ad'], p['guncel'])
        u['notlar'] = [tuple(x[:3]) + ([tuple(m) for m in x[3]],) for x in notlar.get(pk, [])] or [(u['guncel'], '', 'Google Play’de', [('yeni', 'Uygulama Google Play’de yayında')])]
        UYG.append(u)

    yaz('play.json', play); yaz('notlar.json', notlar); yaz('veri.json', veri)
    # sayfaları üret
    data = types.ModuleType('data')
    data.UYG, data.YAKINDA = UYG, []
    data.DURUM = {'yayinda': 'Google Play’de', 'test': 'Kapalı test', 'hazirlik': 'Yayına hazırlanıyor', 'gelistiriliyor': 'Geliştiriliyor', 'yakinda': 'Yakında'}
    sys.modules['data'] = data
    os.environ['SITE_CIKTI'] = CIKTI
    exec(compile(open(os.path.join(KOK, 'sablon.py'), encoding='utf-8').read(), 'sablon.py', 'exec'), {'__name__': 'sablon'})
    goreli_yap(CIKTI)
    surum = surum_isle(CIKTI)
    canli = os.environ.get('CANLI_KLASOR')
    if canli: canli_kopya(CIKTI, canli, surum)
    print(f'Site hazır: {len(UYG)} uygulama, sürüm {surum[:10]} → {CIKTI}')


def sayfalar(kok):
    return sorted(os.path.relpath(os.path.join(d, f), kok).replace(os.sep, '/') for d, _, fs in os.walk(kok) for f in fs if f.endswith('.html'))


def surum_isle(kok):
    """Tüm dosyalardan sürüm parmak izi çıkarır ve her sayfaya gömer (canlı yenileme bununla karşılaştırır)."""
    import hashlib
    h = hashlib.sha256()
    for d, _, fs in sorted(os.walk(kok)):
        for f in sorted(fs):
            p = os.path.join(d, f); h.update(os.path.relpath(p, kok).encode()); h.update(open(p, 'rb').read())
    surum = h.hexdigest()[:20]
    liste = sayfalar(kok)
    for sayfa in liste:
        yol = os.path.join(kok, sayfa); on = '../' * sayfa.count('/') or './'
        bilgi = json.dumps({'surum': surum, 'sayfa': sayfa, 'kok': on, 'sayfalar': liste}, ensure_ascii=False)
        s = open(yol, encoding='utf-8').read().replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<script>window.MATALI=' + bilgi + '</script>', 1)
        open(yol, 'w', encoding='utf-8').write(s)
    return surum


def canli_kopya(kok, hedef, surum):
    """GitHub Pages'te duran güncel kopya: matali.com.tr içeriğini buradan yeniler. Arama motorları dizine eklemez."""
    shutil.rmtree(hedef, ignore_errors=True); shutil.copytree(kok, hedef)
    for sayfa in sayfalar(hedef):
        yol = os.path.join(hedef, sayfa)
        s = open(yol, encoding='utf-8').read().replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
        open(yol, 'w', encoding='utf-8').write(s)
    json.dump({'surum': surum, 'zaman': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'sayfalar': sayfalar(hedef)},
              open(os.path.join(hedef, 'surum.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    open(os.path.join(hedef, '.nojekyll'), 'w').close()


def goreli_yap(kok):
    """Kök-göreli bağlantıları (/assets/…) göreli yapar; site her klasörde ve her hosting'de çalışır."""
    for d, _, ds in os.walk(kok):
        for f in ds:
            if not f.endswith('.html'): continue
            yol = os.path.join(d, f); derinlik = os.path.relpath(yol, kok).count(os.sep)
            on = '../' * derinlik or './'
            s = open(yol, encoding='utf-8').read()
            def duzelt(m):
                attr, q, p = m.group(1), m.group(2), m.group(3)
                if p.startswith('//'): return m.group(0)
                yol_, _, frag = p.partition('#')
                if yol_ == '': yol_ = 'index.html'
                elif yol_.endswith('/'): yol_ = yol_[1:] + 'index.html'
                else: yol_ = yol_[1:]
                return f'{attr}={q}{on}{yol_}' + ('#' + frag if frag else '') + q
            s = re.sub(r'(href|src|data-buyuk)=(["\'])(/[^"\']*)\2', duzelt, s)
            open(yol, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    main()
