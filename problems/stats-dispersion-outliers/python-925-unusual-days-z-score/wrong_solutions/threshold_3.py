# Expected verdict: WA
# Bug: Uses |z| > 3, so most unusual days are missed
# Bug (vi): Dùng |z| > 3 nên bỏ sót phần lớn ngày bất thường
import numpy as np
import pandas as pd


def solve(daily_revenue):
    df = daily_revenue.copy()
    g = df.groupby("store")["revenue_m"]
    df["z"] = (df["revenue_m"] - g.transform("mean")) / g.transform("std")
    out = df[df["z"].abs() > 3].copy()
    out["z"] = out["z"].round(2)
    out["direction"] = np.where(out["z"] > 0, "high", "low")
    return out[["store", "date", "revenue_m", "z", "direction"]].sort_values(["store", "date"])
