# Expected verdict: WA
# Bug: Uses relative_mde as an absolute difference (MDE = 0.1 instead of p1 × 0.1)
# Bug (vi): Dùng relative_mde như chênh lệch tuyệt đối (MDE = 0.1 thay vì p1 × 0.1)
import numpy as np
import pandas as pd


import math


def solve(experiments):
    rows = []
    for _, r in experiments.iterrows():
        p1 = float(r["baseline_rate"])
        p2 = p1 + float(r["relative_mde"])
        n = math.ceil((1.96 + 0.8416) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
        rows.append({"experiment": r["experiment"], "n_per_group": n, "total_users": 2 * n,
                     "days_needed": math.ceil(2 * n / int(r["daily_users"]))})
    return pd.DataFrame(rows).sort_values(["days_needed", "experiment"], ascending=[False, True])
