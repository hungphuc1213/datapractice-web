# Expected verdict: WA
# Bug: Weights each store's AOV by its revenue instead of its orders
# Bug (vi): Lấy trọng số AOV theo doanh thu thay vì theo số đơn
import numpy as np
import pandas as pd


def solve(store_month):
    df = store_month.assign(revenue=store_month["orders"] * store_month["aov"])
    g = df.groupby("region")
    true_aov = (df["aov"] * df["revenue"]).groupby(df["region"]).sum() / g["revenue"].sum()
    naive = g["aov"].mean()
    out = pd.DataFrame({"true_aov": true_aov.round(0), "naive_aov": naive.round(0),
                        "gap_pct": ((naive - true_aov) / true_aov * 100).round(2)}).reset_index()
    return out.sort_values("region")
