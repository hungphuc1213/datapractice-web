# Expected verdict: WA
# Bug: Forgets the √2 in erfc(z / √2)
# Bug (vi): Quên √2 trong erfc(z / √2)
import numpy as np
import pandas as pd


import math


def solve(daily_revenue, targets):
    g = daily_revenue.groupby("store")["revenue_m"].agg(mean_m="mean", sd_m="std").reset_index()
    out = g.merge(targets, on="store")
    z = (out["target_m"] - out["mean_m"]) / out["sd_m"]
    out["p_hit_target"] = [0.5 * math.erfc(v) for v in z]   # P(X > target)
    out["mean_m"] = out["mean_m"].round(2)
    out["sd_m"] = out["sd_m"].round(2)
    out["p_hit_target"] = out["p_hit_target"].round(3)
    return out[["store", "mean_m", "sd_m", "target_m", "p_hit_target"]].sort_values("store")
