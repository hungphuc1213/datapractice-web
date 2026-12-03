# Expected verdict: WA
# Bug: Swaps the labels: mean > median is called left-skewed
# Bug (vi): Đảo nhãn: mean > median bị gọi là lệch trái
import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")["amount_k"]
    out = pd.DataFrame({"mean_k": g.mean(), "median_k": g.median()}).reset_index()
    ratio = out["mean_k"] / out["median_k"]
    out["shape"] = np.select([ratio > 1.05, ratio < 0.95], ["left-skewed", "right-skewed"], default="symmetric")
    out["mean_k"] = out["mean_k"].round(1)
    out["median_k"] = out["median_k"].round(1)
    return out.sort_values("category")
