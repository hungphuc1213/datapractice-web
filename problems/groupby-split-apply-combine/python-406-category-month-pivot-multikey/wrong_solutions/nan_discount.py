# Expected verdict: WA
# Bug: No fillna(0) -> orders without voucher become NaN and sum() silently drops them
# Bug (vi): Không fillna(0) -> đơn không voucher thành NaN và sum() âm thầm bỏ qua
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    d["month"] = d["order_date"].dt.strftime("%Y-%m")
    d["net"] = d["gross_amount"] - d["discount"]
    out = d.groupby(["category", "month"], as_index=False)["net"].sum().rename(columns={"net": "net_revenue"})
    out["net_revenue"] = out["net_revenue"].round(2)
    return out.sort_values(["category", "month"])
