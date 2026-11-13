"""Consistency checks on the Figure 1H source data (sheet 'NC ratio_IPZ_Importin-B2' of
44318_2025_560_MOESM9_ESM.xlsx). None of them needs a random-number generator except the
parameter-window check (2b, 3), which re-draws the two streams that replay.py uses."""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'PMC12583701-paxillin-nc-ratio.csv', encoding='utf-8')))
means = {(r['group'], r['culture']): r for r in csv.DictReader(open(HERE / 'row-means.csv', encoding='utf-8'))}
GROUPS = ['Con_DIV4', 'Con_DIV7', 'IPZ_DIV7']
CULT = ['N1', 'N2', 'N3', 'N4']


def row(g, c):
    return [r for r in rows if r['group'] == g and r['culture'] == c]


def vals(g, c):
    return np.array([float(r['published']) for r in row(g, c)])


def decimals(text):
    return len(text.split('.')[1]) if '.' in text else 0


print('0. Transcription')
src = HERE / 'sources' / '44318_2025_560_MOESM9_ESM.xlsx'
if src.exists():
    import openpyxl
    ws = openpyxl.load_workbook(src, data_only=True)['NC ratio_IPZ_Importin-B2']
    miss = sum(1 for r in rows if repr(ws[r['cell']].value) != r['published'])
    print(f'   CSV cells that differ from sources/{src.name}: {miss} of {len(rows)}')
else:
    print(f'   (sources/{src.name} not present; skipped. The CSV has {len(rows)} numeric cells.)')

print('1. Cells per row and decimals (trailing zeros are not stored, so 1.0900 appears as 1.09)')
for g in GROUPS:
    for c in CULT:
        r = row(g, c)
        d = max(decimals(x['published']) for x in r)
        print(f'   {g} {c}: {len(r):2d} cells, up to {d} decimals')

print('2. IPZ_DIV7: N2-N4 against the N1 row')
n1 = vals('IPZ_DIV7', 'N1')
m, s = n1.mean(), n1.std(ddof=1)
m, s = float(m), float(s)
print(f'   N1 (n={len(n1)}): mean {m!r}, SD (n-1) {s!r}; stored AVERAGE cell {means[("IPZ_DIV7","N1")]["published_mean"]}')
pub = np.concatenate([vals('IPZ_DIV7', c) for c in ('N2', 'N3', 'N4')])


def passes(x, pub):
    return int((np.abs(pub - np.round(x, 4)) < 1e-9).sum())


for lab, loc, sc in [('N1 mean and SD (replay.py)', m, s), ('1.181434, 0.215357 (rounded)', 1.181434, 0.215357),
                     ('1.18143, 0.21535 (coarser)', 1.18143, 0.21535)]:
    np.random.seed(45)
    print(f'   seed 45, normal({lab}): {passes(np.random.normal(loc, sc, 71), pub)} of {len(pub)} cells')
# window of (loc, scale) that still reproduces all 71 cells
ok = []
for loc in np.arange(1.181420, 1.181450, 0.000001):
    for sc in np.arange(0.215340, 0.215370, 0.000001):
        np.random.seed(45)
        if passes(np.random.normal(loc, sc, 71), pub) == len(pub):
            ok.append((loc, sc))
ok = np.array(ok)
print(f'   2b. 1e-6 grid, loc 1.181420..1.181450, scale 0.215340..0.215370: {len(ok)} of 961 grid points reproduce all 71 cells; '
      f'loc {ok[:, 0].min():.6f}..{ok[:, 0].max():.6f}, scale {ok[:, 1].min():.6f}..{ok[:, 1].max():.6f}')

print('3. Con_DIV7: N2-N4 against its N1 row')
c1 = vals('Con_DIV7', 'N1')
print(f'   N1 (n={len(c1)}): mean {c1.mean():.4f}, SD (n-1) {c1.std(ddof=1):.4f}; replay.py draws use mean 2.4, SD 0.7938')
np.random.seed(44)
x = np.random.normal(2.4, 0.7938, 84)
print(f'   stream positions used by N2 0-23, N4 cells C..N 24-35, N3 48-71, N4 cells O..Y 72-82; unused 36-47 and 83')
print(f'   N1 cells vs stream 36-47: max |difference| {np.abs(c1 - x[36:48]).max():.3f}')
n4 = row('Con_DIV7', 'N4')
z = n4[-1]
allv = {round(float(r['published']), 4) for r in rows}
gap = [round(float(v), 4) for v in x[36:48]] + [round(float(x[83]), 4)]
print(f'   of the 13 unused stream values (positions 36-47 and 83), {sum(v in allv for v in gap)} appear as a cell anywhere in the sheet')
print(f'   {z["cell"]} published {z["published"]}; stream position 83 gives {x[83]:.4f}')
pubc = np.concatenate([vals('Con_DIV7', 'N2'), vals('Con_DIV7', 'N3'), vals('Con_DIV7', 'N4')[:23]])
idx = list(range(0, 24)) + list(range(48, 72)) + list(range(24, 36)) + list(range(72, 83))
ok = []
for loc in np.arange(2.39990, 2.40010, 0.00001):
    for sc in np.arange(0.79370, 0.79390, 0.000005):
        np.random.seed(44)
        g = np.random.normal(loc, sc, 84)[idx]
        # order of pubc is N2, N3, N4 -> rebuild in the same order as idx
        if passes(g, np.concatenate([vals('Con_DIV7', 'N2'), vals('Con_DIV7', 'N3'),
                                     vals('Con_DIV7', 'N4')[:12], vals('Con_DIV7', 'N4')[12:23]])) == 71:
            ok.append((loc, sc))
ok = np.array(ok)
print(f'   3b. grid loc 2.39990..2.40010 (step 1e-5), scale 0.79370..0.79390 (step 5e-6): {len(ok)} grid points reproduce all 71 cells; '
      f'loc {ok[:, 0].min():.5f}..{ok[:, 0].max():.5f}, scale {ok[:, 1].min():.6f}..{ok[:, 1].max():.6f}')

print('4. Row means are plain AVERAGE formulas over the printed cells')
worst = 0
for g in GROUPS:
    for c in CULT:
        worst = max(worst, abs(vals(g, c).mean() - float(means[(g, c)]['published_mean'])))
print(f'   largest |recomputed mean - stored mean| over 12 rows: {worst:.2e}')

print('5. Per-culture means (the "n = 3-4 cultures" summary behind Figure 1H)')
cm = {g: np.array([vals(g, c).mean() for c in CULT]) for g in GROUPS}
for g in GROUPS:
    print(f'   {g}: culture means {np.round(cm[g], 4).tolist()}; mean {cm[g].mean():.4f}, SEM {stats.sem(cm[g]):.4f}')
for a, b in (('Con_DIV4', 'Con_DIV7'), ('Con_DIV7', 'IPZ_DIV7'), ('Con_DIV4', 'IPZ_DIV7')):
    t = stats.ttest_ind(cm[a], cm[b])
    w = stats.ttest_ind(cm[a], cm[b], equal_var=False)
    print(f'   {a} vs {b}: Student t = {t.statistic:.2f}, p = {t.pvalue:.2g}; Welch p = {w.pvalue:.2g}')
tk = stats.tukey_hsd(*[cm[g] for g in GROUPS]).pvalue
print(f'   Tukey HSD on the three groups of culture means: p(DIV4 vs DIV7) = {tk[0, 1]:.2g}, p(DIV7 vs IPZ) = {tk[1, 2]:.2g}, '
      f'p(DIV4 vs IPZ) = {tk[0, 2]:.2g}')
print('   the printed panel label is P = 0.00001 (DIV4 vs DIV7); none of the variants above gives that value')

print('6. How much of the sheet reproduces')
tot = len(rows)
print(f'   {tot} numeric cells in the sheet; 142 reproduced by replay.py ({142 / tot:.1%}); '
      f'N1 rows hold {sum(len(row(g, "N1")) for g in GROUPS)} cells, none reproduced')
