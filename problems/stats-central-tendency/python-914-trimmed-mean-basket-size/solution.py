import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for store, s in orders.groupby("store")["basket_k"]:
        s = s.sort_values()
        k = int(len(s) * 0.1)
        rows.append({
            "store": store,
            "mean_k": round(s.mean(), 1),
            "median_k": round(s.median(), 1),
            "trimmed_mean_k": round(s.iloc[k : len(s) - k].mean(), 1),
        })
    return pd.DataFrame(rows).sort_values("store")
