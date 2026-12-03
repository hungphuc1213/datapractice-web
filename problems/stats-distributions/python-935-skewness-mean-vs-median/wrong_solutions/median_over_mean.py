# Expected verdict: WA
# Bug: Uses median / mean, which flips the comparison
# Bug (vi): Dùng median / mean nên so sánh bị đảo
import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")["amount_k"]
    out = pd.DataFrame({"mean_k": g.mean(), "median_k": g.median()}).reset_index()
    ratio = out["median_k"] / out["mean_k"]
    out["shape"] = np.select([ratio > 1.05, ratio < 0.95], ["right-skewed", "left-skewed"], default="symmetric")
    out["mean_k"] = out["mean_k"].round(1)
    out["median_k"] = out["median_k"].round(1)
    return out.sort_values("category")
