#!/usr/bin/env python3
"""veri/harita.csv ve veri/kapsama.csv icin sema denetimi ve proje duzeyinde konu kodu tutarliligi.
Hata varsa cikis kodu 1. Tutarsiz proje kodlari bilgi olarak yazilir (hata sayilmaz)."""
import csv, json, os, re, sys, datetime
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sema = json.load(open(f'{KOK}/sema.json', encoding='utf-8'))
rows = list(csv.DictReader(open(f'{KOK}/veri/harita.csv', encoding='utf-8')))
hata = []
beklenen = [a for a in sema['alanlar']] if isinstance(sema.get('alanlar'), dict) else []
if beklenen and list(rows[0].keys()) != beklenen:
    hata.append(f'sutunlar sema ile uyusmuyor: {list(rows[0].keys())}')
TUR = {'veri_seti', 'model', 'benchmark', 'arac', 'makale', 'rehber', 'risk_listesi', 'standart_cerceve', 'kaynak_listesi'}
KODLAR = set(sema['konu_kodlari'])
gor = set()
for r in rows:
    k = r['kimlik_acik']
    if k in gor: hata.append(f'{k}: yinelenen kimlik')
    gor.add(k)
    if r['tur'] not in TUR: hata.append(f'{k}: tur {r["tur"]}')
    if r['yayimlayan_altaysec'] not in ('evet', 'hayir'): hata.append(f'{k}: yayimlayan_altaysec')
    if r['dil_aciklamada_tr'] not in ('evet', 'hayir', ''): hata.append(f'{k}: dil_aciklamada_tr')
    if r['gecitli'] not in ('evet', 'hayir'): hata.append(f'{k}: gecitli')
    if not re.match(r'https?://', r['baglanti']): hata.append(f'{k}: baglanti')
    for kod in filter(None, r['konu_kodlari'].split(';')):
        if kod not in KODLAR: hata.append(f'{k}: bilinmeyen konu kodu {kod}')
    try: datetime.date.fromisoformat(r['erisim_tarihi'])
    except ValueError: hata.append(f'{k}: erisim_tarihi')
    if r['son_guncelleme']:
        try: datetime.date.fromisoformat(r['son_guncelleme'])
        except ValueError: hata.append(f'{k}: son_guncelleme')
# proje duzeyinde kod tutarliligi (kok depo baglantilari)
proje = {}
for r in rows:
    m = re.match(r'https://(?:github\.com|huggingface\.co/(?:datasets/|spaces/)?)/?([^/]+)/([^/#?]+)/?$', r['baglanti'])
    if m: proje.setdefault((m.group(1).lower(), m.group(2).lower()), []).append(r)
tutarsiz = [(p, sorted({r['konu_kodlari'] for r in v})) for p, v in proje.items() if len({r['konu_kodlari'] for r in v}) > 1]
bos = {a: sum(not r[a] for r in rows) for a in ('lisans_kart', 'revizyon', 'son_guncelleme')}
print(f'satir {len(rows)}; bos alanlar {bos}; proje kodu tutarsiz {len(tutarsiz)}')
for p, v in tutarsiz: print('  bilgi:', '/'.join(p), v)
print('\n'.join(hata) or 'sema denetimi temiz')
sys.exit(1 if hata else 0)
