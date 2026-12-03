# Expected verdict: WA
# Bug: Uses the mean and SD of all stores together
# Bug (vi): Dùng mean và SD của toàn bộ cửa hàng gộp lại
import numpy as np
import pandas as pd


def solve(daily_revenue):
    df = daily_revenue.copy()
    g = df.groupby("store")["revenue_m"]
    df["z"] = (df["revenue_m"] - df["revenue_m"].mean()) / df["revenue_m"].std()
    out = df[df["z"].abs() > 2].copy()
    out["z"] = out["z"].round(2)
    out["direction"] = np.where(out["z"] > 0, "high", "low")
    return out[["store", "date", "revenue_m", "z", "direction"]].sort_values(["store", "date"])
