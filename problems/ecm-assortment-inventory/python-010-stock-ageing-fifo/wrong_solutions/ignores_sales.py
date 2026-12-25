# Expected verdict: WA
# Bug: Ages everything that was received, sold or not
# Bug (vi): Tính tuổi mọi thứ đã nhập, dù đã bán hay chưa
import numpy as np
import pandas as pd


def solve(receipts, sales):
    r = receipts.sort_values(["sku", "received_date"], ascending=[True, True]).merge(sales, on="sku")
    r["cum"] = r.groupby("sku")["units"].cumsum()
    r["left"] = (r["cum"]).clip(lower=0)
    r["left"] = np.minimum(r["left"], r["units"])
    age = (pd.Timestamp("2026-06-30") - r["received_date"]).dt.days
    r["d0"] = r["left"].where(age <= 60, 0)
    r["d61"] = r["left"].where((age > 60) & (age <= 120), 0)
    r["d121"] = r["left"].where(age > 120, 0)
    g = r.groupby("sku")[["left", "d0", "d61", "d121"]].sum()
    g.columns = ["stock_units", "age_0_60", "age_61_120", "age_over_120"]
    g["old_stock_pct"] = (g["age_over_120"] / g["stock_units"].replace(0, np.nan) * 100).round(2)
    return g.reset_index().sort_values("sku")
