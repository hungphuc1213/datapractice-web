# Expected verdict: WA
# Bug: Returns P(X < target) instead of P(X > target)
# Bug (vi): Trả về P(X < chỉ tiêu) thay vì P(X > chỉ tiêu)
import numpy as np
import pandas as pd


import math


def solve(daily_revenue, targets):
    g = daily_revenue.groupby("store")["revenue_m"].agg(mean_m="mean", sd_m="std").reset_index()
    out = g.merge(targets, on="store")
    z = (out["target_m"] - out["mean_m"]) / out["sd_m"]
    out["p_hit_target"] = [1 - 0.5 * math.erfc(v / math.sqrt(2)) for v in z]   # P(X > target)
    out["mean_m"] = out["mean_m"].round(2)
    out["sd_m"] = out["sd_m"].round(2)
    out["p_hit_target"] = out["p_hit_target"].round(3)
    return out[["store", "mean_m", "sd_m", "target_m", "p_hit_target"]].sort_values("store")
