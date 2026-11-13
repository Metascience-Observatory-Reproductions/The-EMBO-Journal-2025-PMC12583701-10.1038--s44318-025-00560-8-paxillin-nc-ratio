"""Regenerate the Figure 1H source-data cells that a seeded NumPy generator reproduces.

Sheet 'NC ratio_IPZ_Importin-B2' of 44318_2025_560_MOESM9_ESM.xlsx (EMBO J 44:5965-5992, 2025).
Uses NumPy only. Writes compare.csv and exits non-zero unless every cell listed below equals
the generated value rounded to the four decimals printed in the sheet.

Recipe (legacy NumPy generator, one seed per group, draws taken in order):

  IPZ_DIV7   np.random.seed(45); x = np.random.normal(mean(N1), sd(N1), 71)
             x[0:26] -> N2, x[26:52] -> N3, x[52:71] -> N4  (N1 = the 11 six-decimal cells)
  Con_DIV7   np.random.seed(44); x = np.random.normal(2.4, 0.7938, 84)
             x[0:24] -> N2, x[24:36] -> N4 cells C..N, x[48:72] -> N3, x[72:83] -> N4 cells O..Y
             (x[36:48] and x[83] are not published cells that match; see checks.py)
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DECIMALS = 4

rows = list(csv.DictReader(open(HERE / 'PMC12583701-paxillin-nc-ratio.csv', encoding='utf-8')))


def cells(group, culture):
    return [r for r in rows if r['group'] == group and r['culture'] == culture]


def col(r):  # 'AB25' -> 'AB'
    return ''.join(ch for ch in r['cell'] if ch.isalpha())


# --- IPZ_DIV7: N(mean, SD of its own N1 row), seed 45 ---------------------------------------------
n1 = np.array([float(r['published']) for r in cells('IPZ_DIV7', 'N1')])
mean_n1, sd_n1 = float(n1.mean()), float(n1.std(ddof=1))
np.random.seed(45)
x_ipz = np.random.normal(mean_n1, sd_n1, 71)
# (position range in the stream, culture, first cell index in that culture's row)
plan = [('IPZ_DIV7', 'N2', x_ipz, 0, 26, 0), ('IPZ_DIV7', 'N3', x_ipz, 26, 52, 0),
        ('IPZ_DIV7', 'N4', x_ipz, 52, 71, 0)]

# --- Con_DIV7: N(2.4, 0.7938), seed 44 ------------------------------------------------------------
np.random.seed(44)
x_con = np.random.normal(2.4, 0.7938, 84)
plan += [('Con_DIV7', 'N2', x_con, 0, 24, 0),
         ('Con_DIV7', 'N3', x_con, 48, 72, 0),
         ('Con_DIV7', 'N4', x_con, 24, 36, 0),    # cells C16:N16
         ('Con_DIV7', 'N4', x_con, 72, 83, 12)]   # cells O16:Y16 (Z16 is not reproduced)

out, bad = [], 0
tally = {}
for group, culture, x, lo, hi, first in plan:
    pub_cells = cells(group, culture)[first:first + (hi - lo)]
    assert len(pub_cells) == hi - lo, (group, culture)
    for pos, r in zip(range(lo, hi), pub_cells):
        pub, gen = float(r['published']), float(x[pos])
        ok = abs(pub - round(gen, DECIMALS)) < 1e-9
        bad += not ok
        d = pub - gen
        out.append({'group': group, 'culture': culture, 'cell': r['cell'], 'stream_position': pos,
                    'published': r['published'], 'generated': repr(gen),
                    'diff': '0' if d == 0 else f'{d:.2e}'})
        t = tally.setdefault((group, culture), [0, 0]); t[0] += ok; t[1] += 1

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator='\n')
    w.writeheader(); w.writerows(out)

print(f'IPZ_DIV7 parameters: mean(N1) = {mean_n1!r}, SD(N1) = {sd_n1!r}')
for (g, c), (k, n) in tally.items():
    print(f'  {g} {c}: {k} of {n} cells equal the generated value rounded to {DECIMALS} decimals')
total = sum(n for _, n in tally.values())
print(f'{total - bad} of {total} cells reproduced.')
sys.exit(1 if bad else 0)
