# Expected verdict: WA
# Bug: Rounds k instead of truncating it (int)
# Bug (vi): Làm tròn k thay vì lấy phần nguyên (int)
import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for store, s in orders.groupby("store")["basket_k"]:
        s = s.sort_values()
        k = int(round(len(s) * 0.1 + 0.49))
        rows.append({
            "store": store,
            "mean_k": round(s.mean(), 1),
            "median_k": round(s.median(), 1),
            "trimmed_mean_k": round(s.iloc[k : len(s) - k].mean(), 1),
        })
    return pd.DataFrame(rows).sort_values("store")
