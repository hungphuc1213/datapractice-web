# Expected verdict: WA
# Bug: Uses the population standard deviation (ddof=0, like `np.std`) instead of the sample one
# Bug (vi): Dùng độ lệch chuẩn tổng thể (ddof=0, như `np.std`) thay vì độ lệch chuẩn mẫu
import numpy as np
import pandas as pd


def solve(daily_revenue):
    g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(
        mean_revenue="mean", sd_revenue=lambda s: np.std(s)
    )
    g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
    return g.round(2).sort_values("cv_pct")
