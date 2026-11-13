"""Checks on Supplementary Fig. 7d and 10h of PMC11890592 that need no random-number generator
(run replay.py first: it writes compare.csv, which these checks read).

1. The Mean and SD rows of the source-data sheets against the columns they average.
2. The 13 cells that differ from the generated value by a whole multiple of 10.
3. Rows 1-15 against rows 16-30 of every column.
4. The published p-values, recomputed from the source data.
5. The same tests with the 13 offset cells set back to their generated values.

Run:  python checks.py      (numpy and scipy >= 1.11)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent


def read(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


T7, T10 = read("suppl_fig7d.csv"), read("suppl_fig10h.csv")
COLS7 = ["WT -", "WT +", "TLR4 KO -", "TLR4 KO +"]
COLS10 = ["DMSO", "+ Yoda1", "+ GsMTx4"]
data = {("7d", c): np.array([float(r[c]) for r in T7]) for c in COLS7}
data |= {("10h", c): np.array([float(r[c]) for r in T10]) for c in COLS10}
cmp_rows = read("compare.csv")
offset_cells = []
gen = {k: data[k].copy() for k in data}
for r in cmp_rows:
    d = float(r["diff"])
    if abs(d) > 1e-6:
        offset_cells.append((r["figure"], r["column"], int(r["cell"]), float(r["published"]), float(r["generated"]), d))
        gen[(r["figure"], r["column"])][int(r["cell"]) - 1] = float(r["generated"])

print("1. Mean / SD rows of the sheets (Excel formulas AVERAGE and STDEV over all 30 rows)")
print("   column        published mean  recomputed(30)  recomputed(rows 1-15)   published SD  recomputed(30)")
for r in read("suppl_summary_rows.csv"):
    x = data[(r["figure"], r["column"])]
    print(f"   {r['figure']:>3} {r['column']:<10} {float(r['mean_published']):>14.6f} {x.mean():>15.6f} "
          f"{x[:15].mean():>17.6f} {float(r['sd_published']):>16.6f} {x.std(ddof=1):>14.6f}")
print("   The sheets' summary rows are computed over all 30 rows, including the offset cells and rows 16-30.")

print("\n2. Cells that differ from the generated value (published - generated)")
print("   panel column      cell  published    generated        difference")
for fig, col, cell, pub, g, d in offset_cells:
    print(f"   {fig:>4} {col:<10} {cell:>4} {pub:>10.7g} {g:>14.7f}   {d:+.7f}  (multiple of 10: {abs(d - round(d / 10) * 10) < 1e-6})")
ds = [round(c[5]) for c in offset_cells]
print(f"   {len(ds)} cells; offsets {sorted(ds)}; {sum(d > 0 for d in ds)} raised, {sum(d < 0 for d in ds)} lowered.")
print("   Each published value keeps the full 7-decimal fraction of the generated value; only the integer part moved.")

print("\n3. Rows 1-15 (generated) against rows 16-30 (not reproduced), per column")
print("   column        n  mean(1-15)  SD(1-15)  mean(16-30)  SD(16-30)  integer-valued cells in rows 16-30")
for (fig, col), x in data.items():
    h, t = x[:15], x[15:]
    print(f"   {fig:>3} {col:<10} {len(x):>2} {h.mean():>10.2f} {h.std(ddof=1):>9.2f} {t.mean():>12.2f} {t.std(ddof=1):>10.2f}"
          f"  {int(np.sum(t == np.round(t)))}")
n_int_head = sum(int(np.sum(x[:15] == np.round(x[:15]))) for x in data.values())
n_int_tail = sum(int(np.sum(x[15:] == np.round(x[15:]))) for x in data.values())
print(f"   integer-valued cells: {n_int_head} of 105 in rows 1-15, {n_int_tail} of 105 in rows 16-30 "
      "(Yoda1, cell 19: 55).")
print("   No generator in the screen's index reproduces rows 16-30 (see screen/ and scan_workbook.py output).")


def fmt(p):
    return "<1e-6" if p < 1e-6 else f"{p:.3g}"


def tests(d, label):
    print(f"   [{label}]")
    g = [d[("10h", c)] for c in COLS10]
    p = stats.dunnett(g[1], g[2], control=g[0], random_state=0).pvalue
    print(f"   Fig. 10h one-way ANOVA + Dunnett vs DMSO: + Yoda1 p = {fmt(p[0])} (published p<0.0001), "
          f"+ GsMTx4 p = {p[1]:.4f} (published p=0.1056)")
    q = stats.tukey_hsd(*[d[("7d", c)] for c in COLS7]).pvalue
    print(f"   Fig. 7d Tukey (all four groups pooled): WT- vs WT+ p = {fmt(q[0, 1])} (published p<0.0001), "
          f"WT- vs KO- p = {q[0, 2]:.4f} (published p=0.8729), KO- vs KO+ p = {q[2, 3]:.4f} (published p=0.1036)")


print("\n4. Published p-values recomputed from the source data (panel values read from the figures, Suppl. Info.)")
tests(data, "all 30 rows as published")
print("   Panel 10h's 0.1056 is reproduced (scipy integrates Dunnett numerically: the 4th decimal varies by 0.0002 with its seed); the two non-significant p-values of panel 7d are close but not equal")
print("   under this test (Prism's exact two-way ANOVA post-hoc settings are not stated).")
tests({k: v[:15] for k, v in data.items()}, "rows 1-15 only")

print("\n5. Same tests with the 13 offset cells replaced by their generated values")
tests(gen, "offset cells reverted")
