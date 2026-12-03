# Expected verdict: WA
# Bug: Defines new customers by signup month instead of first-order month
# Bug (vi): Định nghĩa khách mới theo tháng đăng ký thay vì tháng đơn đầu tiên
import numpy as np
import pandas as pd


def solve(customers, orders):
    o = orders.merge(customers[["customer_id", "signup_date"]], on="customer_id")
    o["month"] = o["order_date"].dt.strftime("%Y-%m")
    o["new_id"] = o["customer_id"].where(o["signup_date"].dt.strftime("%Y-%m") == o["month"])
    out = o.groupby("month", as_index=False).agg(revenue=("amount_usd", "sum"), orders=("order_id", "count"), customers=("customer_id", "nunique"), new_customers=("new_id", "nunique"))
    out["returning_customers"] = out["customers"] - out["new_customers"]
    out["aov"] = (out["revenue"] / out["orders"]).round(2)
    out["revenue_growth_pct"] = (out["revenue"].pct_change() * 100).round(1)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("month")[["month", "revenue", "orders", "customers", "new_customers", "returning_customers", "aov", "revenue_growth_pct"]]
