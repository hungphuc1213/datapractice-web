import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    d["month"] = d["order_date"].dt.strftime("%Y-%m")
    d["net"] = d["gross_amount"] - d["discount"].fillna(0)
    out = d.groupby(["category", "month"], as_index=False)["net"].sum().rename(columns={"net": "net_revenue"})
    out["net_revenue"] = out["net_revenue"].round(2)
    return out.sort_values(["category", "month"])
