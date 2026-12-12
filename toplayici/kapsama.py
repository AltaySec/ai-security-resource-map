#!/usr/bin/env python3
"""veri/harita.csv -> veri/kapsama.csv (konu x kaynak turu x Turkce isareti) ve gorseller/kapsama.svg|png (sayisiz matris).
Turkce isareti: kart dil etiketinde 'tr' var ya da kart/README/ozet metninde 'Turkce'/'Turkiye' gecisi var (gevsek).
tr_kart_en_cok_4_dil: kart etiketinde 'tr' var ve etiket sayisi 4'u gecmiyor (cok dilli kartlar sayilmaz). Elle dil kontrolu ayri sutundur ve bos olabilir."""
import csv, os, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(f'{KOK}/veri/harita.csv', encoding='utf-8')))
TARIH = max(r['erisim_tarihi'] for r in rows)
KONULAR = [f'LLM{i:02d}' for i in range(1, 11)] + [f'ASI{i:02d}' for i in range(1, 11)] + ['kodsuz']
TURLER = ['veri_seti', 'model', 'benchmark', 'arac', 'makale', 'rehber', 'risk_listesi', 'standart_cerceve', 'kaynak_listesi']

def tr_kart(r): return 'tr' in [x.strip().lower() for x in r['dil_kart_etiketi'].split(';')]
def tr_az_dilli(r):
    """Kart dil etiketinde 'tr' var ve etiket sayisi en fazla 4 (cok dilli kartlar disarida)."""
    e = [x.strip().lower() for x in r['dil_kart_etiketi'].split(';') if x.strip()]
    return 'tr' in e and len(e) <= 4
def tr_ac(r): return r['dil_aciklamada_tr'] == 'evet'
hucre = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
for r in rows:
    for k in (r['konu_kodlari'].split(';') if r['konu_kodlari'] else ['kodsuz']):
        h = hucre[(k, r['tur'])]
        h[0] += 1; h[1] += tr_kart(r); h[2] += tr_ac(r); h[3] += (tr_kart(r) or tr_ac(r)); h[4] += tr_az_dilli(r)
with open(f'{KOK}/veri/kapsama.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['konu_kodu', 'tur', 'kaynak_sayisi', 'tr_kart_etiketi', 'tr_aciklamada', 'tr_isaretli_herhangi', 'tr_kart_en_cok_4_dil', 'sayim_tarihi'])
    for k in KONULAR:
        for t in TURLER:
            h = hucre.get((k, t))
            if h: w.writerow([k, t, *h, TARIH])
# gorsel
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch
os.makedirs(f'{KOK}/gorseller', exist_ok=True)
fig, ax = plt.subplots(figsize=(9, 8))
renk = {0: '#f3f4f6', 1: '#9db4d6', 2: '#1f6f50'}
for i, k in enumerate(KONULAR):
    for j, t in enumerate(TURLER):
        h = hucre.get((k, t))
        d = 0 if not h else (2 if h[3] else 1)
        ax.add_patch(Rectangle((j, len(KONULAR) - 1 - i), 1, 1, facecolor=renk[d], edgecolor='white', lw=2))
ax.set_xlim(0, len(TURLER)); ax.set_ylim(0, len(KONULAR))
ax.set_xticks([j + .5 for j in range(len(TURLER))]); ax.set_xticklabels(TURLER, rotation=40, ha='right', fontsize=9)
ax.set_yticks([len(KONULAR) - 1 - i + .5 for i in range(len(KONULAR))]); ax.set_yticklabels(KONULAR, fontsize=9)
ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.set_title(f'Konu ve kaynak türü kapsaması (veri anı {TARIH})', fontsize=11, loc='left')
ax.legend(handles=[Patch(color=renk[0], label='kaynak yok'), Patch(color=renk[1], label='kaynak var, Türkçe işareti yok'),
                   Patch(color=renk[2], label='en az bir kaynakta Türkçe işareti var')],
          loc='upper center', bbox_to_anchor=(0.5, -0.22), ncol=3, frameon=False, fontsize=8)
fig.text(0.01, 0.005, 'Konu kodları OWASP LLM 2026 ve ASI 2026; atama AltaySec\'e aittir. Hücrede sayı yok; sayılar veri/kapsama.csv içinde.', fontsize=7)
fig.tight_layout(rect=(0, 0.02, 1, 1))
fig.savefig(f'{KOK}/gorseller/kapsama.svg'); fig.savefig(f'{KOK}/gorseller/kapsama.png', dpi=150)
# boslukları yazdir (README yazimi icin)
for k in KONULAR:
    print(k, ''.join(('.' if not hucre.get((k,t)) else ('T' if hucre[(k,t)][3] else 'x')) for t in TURLER))
print(TURLER)
