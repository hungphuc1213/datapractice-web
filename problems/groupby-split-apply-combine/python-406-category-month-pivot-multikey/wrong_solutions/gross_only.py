# Expected verdict: WA
# Bug: Forgets to subtract the discount
# Bug (vi): Quên trừ giảm giá
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    d["month"] = d["order_date"].dt.strftime("%Y-%m")
    out = d.groupby(["category", "month"], as_index=False)["gross_amount"].sum().rename(columns={"gross_amount": "net_revenue"})
    out["net_revenue"] = out["net_revenue"].round(2)
    return out.sort_values(["category", "month"])
