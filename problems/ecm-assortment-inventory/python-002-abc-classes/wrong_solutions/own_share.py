# Expected verdict: WA
# Bug: Compares each product's own share with the limits, not the cumulative share
# Bug (vi): So tỷ trọng riêng của sản phẩm với các mốc thay vì tỷ trọng cộng dồn
import numpy as np
import pandas as pd


def solve(sales):
    g = sales.groupby("sku", as_index=False)["revenue"].sum()
    g = g.sort_values(["revenue", "sku"], ascending=[False, True])
    share = g["revenue"] / g["revenue"].sum() * 100
    cum = share.cumsum()
    key = 100 - share
    g["cum_share_pct"] = cum.round(2)
    g["abc_class"] = np.where(key < 80, "A", np.where(key < 95, "B", "C"))
    return g
