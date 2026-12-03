import numpy as np
import pandas as pd


def solve(store_month):
    df = store_month.assign(revenue=store_month["orders"] * store_month["aov"])
    g = df.groupby("region")
    true_aov = g["revenue"].sum() / g["orders"].sum()
    naive = g["aov"].mean()
    out = pd.DataFrame({
        "true_aov": true_aov.round(0),
        "naive_aov": naive.round(0),
        "gap_pct": ((naive - true_aov) / true_aov * 100).round(2),
    }).reset_index()
    return out.sort_values("region")
