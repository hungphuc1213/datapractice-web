# Expected verdict: WA
# Bug: Averages order amounts instead of per-customer spend
# Bug (vi): Lấy trung bình giá trị đơn thay vì chi tiêu theo khách
import numpy as np
import pandas as pd


def solve(orders):
    c = orders.groupby("customer_id").agg(orders=("order_id", "count"), sub=("is_subscription", "any"))
    seg = c["sub"].map({True: "Subscriber", False: "One-off"})
    o = orders.assign(segment=orders["customer_id"].map(seg))
    out = o.groupby("segment", as_index=False).agg(customers=("customer_id", "nunique"), avg_spend=("amount_usd", "mean"), median_spend=("amount_usd", "median"))
    out["avg_orders"] = out["segment"].map(c.assign(segment=seg).groupby("segment")["orders"].mean())
    out[["avg_orders", "avg_spend", "median_spend"]] = out[["avg_orders", "avg_spend", "median_spend"]].round(2)
    return out.sort_values("segment")[["segment", "customers", "avg_orders", "avg_spend", "median_spend"]]
