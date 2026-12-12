#!/usr/bin/env python3
"""Kaynak haritasi toplayicisi.
Girdi: tohum.csv (kimlik_acik, baglanti, tur_kodu, konu_kodlari) ve isteğe bağlı toplayici/elle_adlar.csv
Cikti: veri/harita.csv, veri/harita.parquet (pyarrow varsa), veri/erisilemeyen.csv
Yalniz kamuya acik API ve sayfalar okunur. Veri dosyasi indirilmez, model calistirilmaz.
GitHub icin GITHUB_TOKEN ortam degiskeni kullanilir; dosyaya yazilmaz. HF belirteci kullanilmaz.
GITHUB_TOKEN yoksa GitHub istekleri oran siniri nedeniyle (HTTP 403/429) buyuk olcude basarisiz olur ve tablo eksik kalir
(yayimlanan surumde token'siz kosu 525 yerine yaklasik 377 satir uretti). Bu yuzden betik token yokken durur.
Eksik tabloyu bilerek kabul etmek icin: --eksik-kabul. Dusen satir orani %5'i asarsa betik yine durur (cikis kodu 3).
Her kosuda ham API yanitlarinin SHA-256 ozeti veri/ham_yanit_ozeti.csv dosyasina yazilir."""
import csv, hashlib, json, os, re, sys, time, datetime, urllib.request, urllib.error, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = 'ai-security-resource-map-collector/1.0 (open research)'
BUGUN = os.environ.get('ERISIM_TARIHI') or datetime.date.today().isoformat()
ALTAYSEC_SAHIPLERI = {'altaysec', 'fevziegeyurtsevenler', '3nesdeniz'}
TR_RX = re.compile(r'Turkish|T[üu]rk[çc]e|T[üu]rkiye|\btr[-_]TR\b', re.I)
GH_TOKEN = os.environ.get('GITHUB_TOKEN', '')
HAM = {}   # url -> (http kodu, bayt, sha256)
ESIK = 0.05

def get(url, headers=None, limit=600_000, timeout=25, tries=3):
    h = {'User-Agent': UA}; h.update(headers or {})
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                veri = r.read(limit)
                HAM[url] = (r.status, len(veri), hashlib.sha256(veri).hexdigest())
                return r.status, dict(r.headers), veri, r.geturl()
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503) and i < tries - 1:
                time.sleep(2 * (i + 1)); continue
            HAM[url] = (e.code, 0, '')
            return e.code, dict(e.headers or {}), b'', url
        except Exception:
            if i < tries - 1: time.sleep(2); continue
            return 0, {}, b'', url
    return 0, {}, b'', url

def jget(url, headers=None):
    s, h, b, u = get(url, headers, limit=60_000_000, timeout=60)
    try: return s, json.loads(b.decode('utf-8')) if b else None, h
    except Exception: return s, None, h

def gh_headers(extra=None):
    h = {'Accept': 'application/vnd.github+json'}
    if GH_TOKEN: h['Authorization'] = 'Bearer ' + GH_TOKEN
    h.update(extra or {}); return h

def tarih(s): return (s or '')[:10]

def bos(): return dict(ad='', yayimlayan='', dil_kart_etiketi='', dil_aciklamada_tr='', kaynak_beyan_boyut='',
                       lisans_kart='', gecitli='', son_guncelleme='', revizyon='', durum='ok')

def as_list(x):
    if x is None: return []
    return [str(i) for i in x] if isinstance(x, list) else [str(x)]

def hf(url):
    m = re.match(r'https://huggingface\.co/(datasets/|spaces/)?([^/]+/[^/#?]+)', url)
    if not m: return None
    kind = {'datasets/': 'datasets', 'spaces/': 'spaces', None: 'models'}[m.group(1)]
    rid = m.group(2)
    s, d, _ = jget(f'https://huggingface.co/api/{kind}/{rid}')
    o = bos()
    if s != 200 or not d: o['durum'] = f'erisilemedi_{s}'; return o
    card = d.get('cardData') or {}
    o['ad'] = d.get('id') or rid
    o['yayimlayan'] = (d.get('author') or o['ad'].split('/')[0])
    o['lisans_kart'] = ';'.join(as_list(card.get('license'))) or next((t[8:] for t in d.get('tags', []) if t.startswith('license:')), '')
    langs = as_list(card.get('language')) or [t[9:] for t in d.get('tags', []) if t.startswith('language:')]
    o['dil_kart_etiketi'] = ';'.join(langs)
    o['kaynak_beyan_boyut'] = ';'.join(as_list(card.get('size_categories')) or [t[16:] for t in d.get('tags', []) if t.startswith('size_categories:')])
    g = d.get('gated'); o['gecitli'] = 'evet' if g else 'hayir'
    o['son_guncelleme'] = tarih(d.get('lastModified')); o['revizyon'] = d.get('sha') or ''
    pref = {'datasets': 'datasets/', 'spaces': 'spaces/', 'models': ''}[kind]
    s2, _, b2, _ = get(f'https://huggingface.co/{pref}{o["ad"]}/raw/main/README.md', limit=200_000)
    metin = b2.decode('utf-8', 'ignore') if s2 == 200 else ''
    o['dil_aciklamada_tr'] = 'evet' if TR_RX.search(metin) else ('hayir' if s2 == 200 else '')
    return o

def gh(url):
    m = re.match(r'https://github\.com/([^/]+)/([^/#?]+)(/.*)?', url)
    if not m: return None
    repo = f'{m.group(1)}/{m.group(2)}'
    s, d, _ = jget(f'https://api.github.com/repos/{repo}', gh_headers())
    o = bos()
    if s != 200 or not d: o['durum'] = f'erisilemedi_{s}'; return o
    o['ad'] = d['full_name']
    if m.group(3):
        o['ad'] += ' (' + m.group(3).strip('/').split('/')[-1] + ')'
    o['yayimlayan'] = d['owner']['login']
    lic = (d.get('license') or {}).get('spdx_id') or ''
    o['lisans_kart'] = lic
    o['son_guncelleme'] = tarih(d.get('pushed_at'))
    o['gecitli'] = 'hayir'
    s2, _, b2, _ = get(f'https://api.github.com/repos/{d["full_name"]}/commits/{d["default_branch"]}',
                       gh_headers({'Accept': 'application/vnd.github.sha'}))
    o['revizyon'] = b2.decode().strip() if s2 == 200 else ''
    s3, _, b3, _ = get(f'https://api.github.com/repos/{d["full_name"]}/readme', gh_headers({'Accept': 'application/vnd.github.raw'}), limit=200_000)
    metin = b3.decode('utf-8', 'ignore') if s3 == 200 else ''
    o['dil_aciklamada_tr'] = 'evet' if TR_RX.search(metin) else ('hayir' if s3 == 200 else '')
    return o

def arxiv_toplu(idler):
    """idler: {kimlik_acik: arxiv_id}; 3 sn aralikla 40'lik gruplar"""
    sonuc = {}
    liste = list(idler.items())
    for i in range(0, len(liste), 40):
        grup = liste[i:i + 40]
        q = ','.join(a for _, a in grup)
        s, _, b, _ = get('https://export.arxiv.org/api/query?max_results=100&id_list=' + urllib.parse.quote(q), timeout=60)
        ns = {'a': 'http://www.w3.org/2005/Atom'}
        bulunan = {}
        if s == 200:
            for e in ET.fromstring(b).findall('a:entry', ns):
                eid = e.find('a:id', ns).text
                mm = re.search(r'abs/(.+?)(v\d+)?$', eid)
                baslik = ' '.join((e.find('a:title', ns).text or '').split())
                if baslik.lower() == 'error': continue
                yaz = [x.find('a:name', ns).text for x in e.findall('a:author', ns)]
                ozet = e.find('a:summary', ns).text or ''
                bulunan[mm.group(1)] = (baslik, yaz, tarih(e.find('a:updated', ns).text), mm.group(2) or '', bool(TR_RX.search(ozet)))
        for kid, a in grup:
            o = bos()
            x = bulunan.get(a)
            if not x: o['durum'] = f'erisilemedi_{s}'
            else:
                o['ad'] = x[0]
                o['yayimlayan'] = (x[1][0] + (' ve ark.' if len(x[1]) > 1 else '')) if x[1] else 'arXiv'
                o['son_guncelleme'] = x[2]; o['revizyon'] = x[3]; o['gecitli'] = 'hayir'
                o['dil_aciklamada_tr'] = 'evet' if x[4] else 'hayir'
            sonuc[kid] = o
        time.sleep(3)
    return sonuc

KURUM = {'genai.owasp.org': 'OWASP GenAI Security Project', 'owaspai.org': 'OWASP AI Exchange',
         'csrc.nist.gov': 'NIST', 'nvlpubs.nist.gov': 'NIST', 'www.nist.gov': 'NIST',
         'www.iso.org': 'ISO', 'committee.iso.org': 'ISO', 'standards.iteh.ai': 'ISO/IEC (iTeh)',
         'eur-lex.europa.eu': 'Avrupa Birliği', 'data.europa.eu': 'Avrupa Birliği',
         'www.kvkk.gov.tr': 'KVKK', 'www.mevzuat.gov.tr': 'Türkiye Cumhuriyeti mevzuatı', 'www.sp.gov.tr': 'Türkiye kamu yayını (sp.gov.tr)'}

def genel(url):
    host = urllib.parse.urlparse(url).netloc
    s, h, b, son = get(url, {'Accept': 'text/html,*/*'}, limit=400_000)
    o = bos(); o['yayimlayan'] = KURUM.get(host, host); o['gecitli'] = 'hayir'
    if s != 200: o['durum'] = f'sayfa_okunamadi_{s}'; return o
    t = b.decode('utf-8', 'ignore')
    m = re.search(r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)', t) or re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
    if m:
        ad = ' '.join(re.sub(r'<[^>]+>', '', m.group(1)).split())
        import html as _h
        ad = _h.unescape(ad)
        o['ad'] = re.split(r'\s[|–—]\s|\s-\s(?=OWASP|NIST|ISO)', ad)[0].strip()
    if o['yayimlayan'] == 'NIST' and o['ad'] and not o['ad'].startswith('NIST'): o['ad'] = 'NIST ' + o['ad']
    lm = h.get('Last-Modified')
    if lm:
        try: o['son_guncelleme'] = datetime.datetime.strptime(lm, '%a, %d %b %Y %H:%M:%S %Z').date().isoformat()
        except Exception: pass
    o['dil_aciklamada_tr'] = 'evet' if TR_RX.search(t) else 'hayir'
    return o

def calistir(satir):
    u = satir['baglanti']
    try:
        if 'huggingface.co/' in u: return hf(u)
        if 'github.com/' in u: return gh(u)
        return genel(u)
    except Exception as e:
        o = bos(); o['durum'] = 'hata'; return o

def http_kodu(durum):
    m = re.search(r'_(\d+)$', durum)
    return m.group(1) if m else ('0' if durum == 'hata' else '')

def kalicilik(durum, url):
    """gecici: oran siniri, sunucu hatasi, ag hatasi (token'siz GitHub 403 dahil). kalici: 401, 404, 410 vb."""
    k = http_kodu(durum)
    if k in ('0', '429') or (k and k.startswith('5')): return 'gecici'
    if k == '403' and 'github.com' in url and not GH_TOKEN: return 'gecici'
    return 'kalici'

def tekille(cikti, dusen):
    """Ayni GitHub deposu (ad + revizyon) birden cok kok depo baglantisiyla gelirse (yeniden adlandirma yonlendirmesi) ilki kalir.
    Alt dizin baglantilari (/tree/..., /blob/...) ayri kaynak sayilir."""
    gor, yeni = {}, []
    for o in cikti:
        if re.match(r'https://github\.com/[^/]+/[^/#?]+/?$', o['baglanti']) and o['revizyon']:
            anahtar = (o['ad'].lower(), o['revizyon'])
            if anahtar in gor:
                dusen.append((o['kimlik_acik'], o['baglanti'], f"yinelenen_{gor[anahtar]}", '', 'yinelenen')); continue
            gor[anahtar] = o['kimlik_acik']
        yeni.append(o)
    return yeni

def main():
    eksik_kabul = '--eksik-kabul' in sys.argv
    tohum = list(csv.DictReader(open(f'{KOK}/tohum.csv', encoding='utf-8')))
    gh_satir = sum('github.com/' in r['baglanti'] for r in tohum)
    if not GH_TOKEN and gh_satir:
        print(f'UYARI: GITHUB_TOKEN yok. {gh_satir} GitHub satirinin cogu oran siniri yuzunden dusecek; tablo eksik cikar.', file=sys.stderr)
        if not eksik_kabul:
            print('Durduruldu. GITHUB_TOKEN tanimlayin ya da eksik tabloyu bilerek kabul etmek icin --eksik-kabul verin.', file=sys.stderr)
            sys.exit(2)
    elle = {}
    p = f'{KOK}/toplayici/elle_adlar.csv'
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding='utf-8')): elle[r['baglanti']] = r
    sonuc = {}
    ax = {}
    for r in tohum:
        m = re.match(r'https?://arxiv\.org/(?:abs|pdf)/([^\s?#]+?)(?:v\d+)?(?:\.pdf)?$', r['baglanti'])
        if m: ax[r['kimlik_acik']] = m.group(1)
    digerleri = [r for r in tohum if r['kimlik_acik'] not in ax]
    with ThreadPoolExecutor(4) as ex:
        for r, o in zip(digerleri, ex.map(calistir, digerleri)): sonuc[r['kimlik_acik']] = o
    sonuc.update(arxiv_toplu(ax))
    alanlar = ['kimlik_acik', 'ad', 'tur', 'yayimlayan', 'yayimlayan_altaysec', 'baglanti', 'dil_kart_etiketi', 'dil_aciklamada_tr',
               'dil_elle', 'kaynak_beyan_boyut', 'lisans_kart', 'gecitli', 'son_guncelleme', 'revizyon', 'erisim_tarihi', 'konu_kodlari']
    cikti, dusen = [], []
    for r in tohum:
        o = sonuc[r['kimlik_acik']]
        e = elle.get(r['baglanti'])
        if e:
            o['ad'] = e['ad'] or o['ad']; o['yayimlayan'] = e.get('yayimlayan') or o['yayimlayan']
            if o['durum'].startswith('sayfa_okunamadi'): o['durum'] = 'sayfa_okunamadi'
        if o['durum'].startswith('erisilemedi') or not o['ad']:
            dusen.append((r['kimlik_acik'], r['baglanti'], o['durum'], http_kodu(o['durum']), kalicilik(o['durum'], r['baglanti']))); continue
        sahip = re.match(r'https://(?:github\.com|huggingface\.co/(?:datasets/|spaces/)?)/?([^/]+)', r['baglanti'])
        ay = (sahip.group(1).lower() in ALTAYSEC_SAHIPLERI) if sahip else False
        cikti.append({'kimlik_acik': r['kimlik_acik'], 'ad': o['ad'], 'tur': r['tur_kodu'], 'yayimlayan': o['yayimlayan'],
                      'yayimlayan_altaysec': 'evet' if ay else 'hayir', 'baglanti': r['baglanti'],
                      'dil_kart_etiketi': o['dil_kart_etiketi'], 'dil_aciklamada_tr': o['dil_aciklamada_tr'], 'dil_elle': '',
                      'kaynak_beyan_boyut': o['kaynak_beyan_boyut'], 'lisans_kart': o['lisans_kart'], 'gecitli': o['gecitli'],
                      'son_guncelleme': o['son_guncelleme'], 'revizyon': o['revizyon'], 'erisim_tarihi': BUGUN,
                      'konu_kodlari': r['konu_kodlari']})
    oran = len(dusen) / max(1, len(tohum))
    if oran > ESIK and not eksik_kabul:
        print(f'HATA: baglantilarin %{oran*100:.0f} okunamadi (esik %{ESIK*100:.0f}); tablo eksik, dosyalar yazilmadi. Cikis kodu 3.', file=sys.stderr)
        sys.exit(3)
    cikti = tekille(cikti, dusen)
    os.makedirs(f'{KOK}/veri', exist_ok=True)
    with open(f'{KOK}/veri/harita.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, alanlar); w.writeheader(); w.writerows(cikti)
    with open(f'{KOK}/veri/erisilemeyen.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['kimlik_acik', 'baglanti', 'durum', 'http_kodu', 'tur']); w.writerows(dusen)
    with open(f'{KOK}/veri/ham_yanit_ozeti.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['url', 'http_kodu', 'bayt', 'sha256'])
        for u in sorted(HAM): w.writerow([u, *HAM[u]])
    try:
        import pyarrow as pa, pyarrow.parquet as pq
        pq.write_table(pa.Table.from_pylist(cikti), f'{KOK}/veri/harita.parquet')
    except ImportError:
        print('pyarrow yok, parquet atlandi', file=sys.stderr)
    print('satir', len(cikti), 'dusen', len(dusen), 'gecici', sum(d[4] == 'gecici' for d in dusen))

if __name__ == '__main__':
    main()
