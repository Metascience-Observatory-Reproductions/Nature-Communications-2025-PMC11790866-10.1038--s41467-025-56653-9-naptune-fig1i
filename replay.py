"""Regenerate the nine replicate columns of Figure 1i's source data (MOESM7, sheet "Figure 1", Q6:Y80).

Each column = logistic curve + scale * NumPy legacy standard normals after np.random.seed(0), drawn as one
15 x 75 block; the panel uses rows 3-14 of it. Writes compare.csv and exits 1 if any cell other than the 16
listed in EDITED differs from round(generated, 6).
usage: python replay.py
"""
import csv
import sys

import numpy as np

t = np.arange(75)
np.random.seed(0)
draws = np.random.normal(0, 1, (15, 75))               # 1,125 draws; row k = draws 75k .. 75k+74


def logistic(top, k):
    return top / (1 + np.exp(-k * (t - 35)))


COLUMNS = {  # sheet column: (generated values, draw row)
    "Q_Replicate1": (logistic(8, 0.1) + 0.50 + 0.5 * draws[3], 3),
    "R_Replicate2": (logistic(8, 0.1) + 0.50 + 0.5 * draws[4], 4),
    "S_Replicate3": (logistic(8, 0.1) + 0.52 + 0.5 * draws[5], 5),
    "T_Replicate1": (logistic(2, 0.03) + 0.2 * draws[6], 6),
    "U_Replicate2": (logistic(2, 0.03) + 0.2 * draws[7], 7),
    "V_Replicate3": (logistic(2, 0.03) + 0.2 * draws[8], 8),
    "W_Replicate1": (logistic(1, 0.01) + 0.1 * draws[12], 12),
    "X_Replicate2": (logistic(1, 0.01) + 0.1 * draws[13], 13),
    "Y_Replicate3": (logistic(1, 0.01) + 0.1 * draws[14], 14),
}
# cells of the target trace that differ from the program (sheet column, time in minutes)
EDITED = {("Q_Replicate1", m) for m in (10, 11, 12, 73, 74)} | \
         {("R_Replicate2", m) for m in (0, 72, 73, 74)} | \
         {("S_Replicate3", m) for m in (2, 5, 7, 10, 11, 13, 74)}

rows = list(csv.DictReader(open("figure1i_source_data.csv")))
out, n_same, unexpected = [], 0, []
for r in rows:
    i = int(r["time_min"])
    o = {"sheet_row": r["sheet_row"], "time_min": i}
    for name, (gen, _) in COLUMNS.items():
        pub = float(r[name])
        diff = pub - gen[i]
        same = round(gen[i], 6) == pub
        o[f"{name}_published"], o[f"{name}_generated"] = r[name], repr(float(gen[i]))
        o[f"{name}_diff"] = "0" if diff == 0 else f"{diff:.2e}"
        if same:
            n_same += 1
        elif (name, i) not in EDITED:
            unexpected.append((name, i, pub, gen[i]))
    out.append(o)
with open("compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

total = len(rows) * len(COLUMNS)
for name, (gen, k) in COLUMNS.items():
    ok = sum(round(gen[int(r["time_min"])], 6) == float(r[name]) for r in rows)
    print(f"{name}: draws {75 * k}-{75 * k + 74}, {ok} of {len(rows)} cells equal round(generated, 6)")
for name, i, pub, g in unexpected:
    print(f"MISMATCH {name} t={i}: published {pub}, generated {g:.6f}")
print(f"{n_same} of {total} published cells reproduced exactly (9 columns x 75 rows); "
      f"{len(EDITED)} target-trace cells differ as listed in EDITED")
sys.exit(1 if unexpected or n_same != total - len(EDITED) else 0)
