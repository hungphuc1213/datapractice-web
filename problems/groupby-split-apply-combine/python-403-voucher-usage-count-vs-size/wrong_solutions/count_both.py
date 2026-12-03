# Expected verdict: WA
# Bug: Uses count on discount for all orders -> NaN rows vanish, every rate is 100
# Bug (vi): Dùng count trên discount cho mọi đơn -> dòng NaN biến mất, tỉ lệ luôn là 100
import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")
    out = pd.DataFrame({"orders": g["discount"].count(), "voucher_orders": g["discount"].count()}).reset_index()
    out["voucher_rate_pct"] = (out["voucher_orders"] / out["orders"] * 100).round(1)
    return out
