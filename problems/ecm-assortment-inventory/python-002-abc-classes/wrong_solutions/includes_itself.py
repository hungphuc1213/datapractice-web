# Expected verdict: WA
# Bug: Classifies with the cumulative share including the product itself
# Bug (vi): Phân nhóm bằng tỷ trọng cộng dồn đã tính cả chính sản phẩm đó
import numpy as np
import pandas as pd


def solve(sales):
    g = sales.groupby("sku", as_index=False)["revenue"].sum()
    g = g.sort_values(["revenue", "sku"], ascending=[False, True])
    share = g["revenue"] / g["revenue"].sum() * 100
    cum = share.cumsum()
    key = cum
    g["cum_share_pct"] = cum.round(2)
    g["abc_class"] = np.where(key < 80, "A", np.where(key < 95, "B", "C"))
    return g
