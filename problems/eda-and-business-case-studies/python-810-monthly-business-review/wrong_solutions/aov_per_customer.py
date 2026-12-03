# Expected verdict: WA
# Bug: AOV divided by customers instead of orders
# Bug (vi): AOV chia cho số khách thay vì số đơn
import numpy as np
import pandas as pd


def solve(customers, orders):
    o = orders.copy()
    o["month"] = o["order_date"].dt.strftime("%Y-%m")
    o["first_month"] = o.groupby("customer_id")["month"].transform("min")
    o["new_id"] = o["customer_id"].where(o["month"] == o["first_month"])
    out = o.groupby("month", as_index=False).agg(revenue=("amount_usd", "sum"), orders=("order_id", "count"), customers=("customer_id", "nunique"), new_customers=("new_id", "nunique"))
    out["returning_customers"] = out["customers"] - out["new_customers"]
    out["aov"] = (out["revenue"] / out["customers"]).round(2)
    out["revenue_growth_pct"] = (out["revenue"].pct_change() * 100).round(1)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("month")[["month", "revenue", "orders", "customers", "new_customers", "returning_customers", "aov", "revenue_growth_pct"]]
