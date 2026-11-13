"""Look for the same generator in every other column of the source-data workbook.

The seven columns of replay.py are the only ones found. This script searches EVERY run of 15 or
more non-integer numbers in every sheet of 41467_2025_57453_MOESM4_ESM.xlsx (Source Data, put it
in sources/) against the seed-0 stream used by replay.py: for each 15-row window (step 5 rows),
each whole-number scale b = 1..80 and each stream position 0..3984, it counts the rows where
value - b*z is within 1e-5 of a whole number. A window with at least 7 such rows is printed. This
test tolerates cells that were moved by a whole number (the offset cells of replay.py).
Output of the run: screen/workbook_scan.txt.

Run:  python scan_workbook.py [path/to/41467_2025_57453_MOESM4_ESM.xlsx]    (numpy, openpyxl; ~1 min)
"""

import sys
from pathlib import Path

import numpy as np
import openpyxl
from numpy.lib.stride_tricks import sliding_window_view

HERE = Path(__file__).resolve().parent
xlsx = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sources" / "41467_2025_57453_MOESM4_ESM.xlsx"
wb = openpyxl.load_workbook(xlsx, data_only=True)
rs = np.random.RandomState(0)
rs.random_sample(1)
Z = sliding_window_view(rs.standard_normal(4000), 15)
n_windows = 0
for ws in wb:
    for c in range(1, ws.max_column + 1):
        col = [ws.cell(r, c).value for r in range(1, ws.max_row + 1)]
        i = 0
        while i < len(col):
            if isinstance(col[i], (int, float)) and not isinstance(col[i], bool):
                j = i
                while j < len(col) and isinstance(col[j], (int, float)) and not isinstance(col[j], bool):
                    j += 1
                run = np.array(col[i:j], float)
                for s in range(0, len(run) - 14, 5):
                    seg = run[s:s + 15]
                    if np.allclose(seg, np.round(seg)):
                        continue                      # whole numbers: uninformative
                    n_windows += 1
                    for b in range(1, 81):
                        res = seg[None, :] - b * Z
                        cnt = (np.abs(res - np.round(res)) < 1e-5).sum(1)
                        for p in np.where(cnt >= 7)[0]:
                            print(f"{ws.title} column {openpyxl.utils.get_column_letter(c)} row {i + 1 + s}: "
                                  f"stream position {p}, scale {b}, {cnt[p]} of 15 rows")
                i = j
            else:
                i += 1
print(f"windows tested: {n_windows}")
