"""Regenerate the first 15 rows of each column of Supplementary Fig. 7d and 10h of PMC11890592
from NumPy's seeded legacy generator, and compare every cell with the published source data.

Paper: Zhu H., Sydor A. M., Yan B.-R., Li R., Boniecki M. T., Lyons C., Cygler M., Muise A. M.,
Maxson M. E., Grinstein S., Raught B., Brumell J. H. "Salmonella exploits LRRK2-dependent plasma
membrane dynamics to invade host cells". Nature Communications 2025; 16: 2329.
https://doi.org/10.1038/s41467-025-57453-x

Source data: 41467_2025_57453_MOESM4_ESM.xlsx, sheets "Supp Figure 7" (panel s7d) and
"Supp Figure 10" (panel s10h), transcribed to suppl_fig7d.csv and suppl_fig10h.csv.

Recipe (one stream, seeded once):
    rs = np.random.RandomState(0)
    rs.random_sample(1)          # one uniform draw first (see README, Technical notes)
    z = rs.standard_normal(205)  # np.random.normal(loc, scale) = loc + scale * z
    value = a + b * z[pos:pos + 15]       # 15 values per column, see COLUMNS below

A cell counts as reproduced when |published - generated| <= 5e-8 (half of the 7th decimal the
sheets print). A cell that does not reproduce but differs from the generated value by a whole
multiple of 10 (to 1e-6) is reported separately as "offset", never as reproduced. Any other
difference is a failure.

Run:  python replay.py      (needs only numpy; exits non-zero on any failure)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

rs = np.random.RandomState(0)
rs.random_sample(1)
z = rs.standard_normal(205)

# (figure, csv file, column, stream position of row 1, a, b): rows 1-15 = a + b * z[pos:pos+15]
COLUMNS = [
    ("7d", "suppl_fig7d.csv", "WT -", 10, 120, 20),
    ("7d", "suppl_fig7d.csv", "TLR4 KO -", 55, 124, 15),
    ("7d", "suppl_fig7d.csv", "TLR4 KO +", 70, 118, 15),
    ("7d", "suppl_fig7d.csv", "WT +", 190, 68, 10),
    ("10h", "suppl_fig10h.csv", "DMSO", 115, 115, 15),
    ("10h", "suppl_fig10h.csv", "+ GsMTx4", 130, 114, 15),
    ("10h", "suppl_fig10h.csv", "+ Yoda1", 145, 78, 10),
]
N = 15
TOL = 5e-8

tables = {}
out = []
tally = {}
for fig, fname, col, pos, a, b in COLUMNS:
    rows = tables.setdefault(fname, list(csv.DictReader(open(HERE / fname, encoding="utf-8"))))
    gen = a + b * z[pos:pos + N]
    t = tally.setdefault((fig, col), {"ok": 0, "offset": 0, "bad": 0, "pos": pos, "map": f"{a} + {b} z"})
    for i in range(N):
        r = rows[i]
        pub = float(r[col])
        d = pub - gen[i]
        if abs(d) <= TOL:
            t["ok"] += 1
        elif abs(d - round(d / 10) * 10) <= 1e-6:
            t["offset"] += 1
        else:
            t["bad"] += 1
        out.append({"figure": fig, "column": col, "cell": r["Cell #"], "sheet_row": r["sheet_row"],
                    "stream_position": pos + i, "published": r[col], "generated": repr(float(gen[i])),
                    "diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{'panel':>5} | {'column':<10} | {'map':>10} | {'stream pos':>10} | reproduced | offset by a multiple of 10")
for (fig, col), t in tally.items():
    print(f"{fig:>5} | {col:<10} | {t['map']:>10} | {t['pos']:>4}-{t['pos'] + N - 1:<5} | {t['ok']:>7}/{N}  | {t['offset']}"
          + (f"   FAILED: {t['bad']}" if t["bad"] else ""))
ok = sum(t["ok"] for t in tally.values())
offset = sum(t["offset"] for t in tally.values())
bad = sum(t["bad"] for t in tally.values())
print(f"\n{ok} of {ok + bad} claimed cells reproduced exactly at the printed precision "
      f"({offset} further cells differ from the generated value by an exact multiple of 10; "
      f"see compare.csv).")
sys.exit(1 if bad else 0)
