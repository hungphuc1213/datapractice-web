# Expected verdict: WA
# Bug: Computes days from one group only (n_per_group / daily_users)
# Bug (vi): Tính số ngày chỉ cho một nhóm (n_per_group / daily_users)
import numpy as np
import pandas as pd


import math


def solve(experiments):
    rows = []
    for _, r in experiments.iterrows():
        p1 = float(r["baseline_rate"])
        p2 = p1 * (1 + float(r["relative_mde"]))
        n = math.ceil((1.96 + 0.8416) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
        rows.append({"experiment": r["experiment"], "n_per_group": n, "total_users": 2 * n,
                     "days_needed": math.ceil(n / int(r["daily_users"]))})
    return pd.DataFrame(rows).sort_values(["days_needed", "experiment"], ascending=[False, True])
