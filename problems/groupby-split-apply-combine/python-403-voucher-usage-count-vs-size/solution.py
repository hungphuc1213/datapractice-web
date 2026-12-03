import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")
    out = pd.DataFrame({"orders": g.size(), "voucher_orders": g["discount"].count()}).reset_index()
    out["voucher_rate_pct"] = (out["voucher_orders"] / out["orders"] * 100).round(1)
    return out
