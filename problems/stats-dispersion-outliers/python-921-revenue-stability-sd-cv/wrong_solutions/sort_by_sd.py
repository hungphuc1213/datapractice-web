# Expected verdict: WA
# Bug: Ranks stability by the standard deviation instead of the CV -> big stores always look less stable
# Bug (vi): Xếp độ ổn định theo độ lệch chuẩn thay vì CV -> cửa hàng lớn luôn trông kém ổn định
import numpy as np
import pandas as pd


def solve(daily_revenue):
    g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(mean_revenue="mean", sd_revenue="std")
    g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
    return g.round(2).sort_values("sd_revenue")
