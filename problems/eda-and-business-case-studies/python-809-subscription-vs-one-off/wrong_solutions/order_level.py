# Expected verdict: WA
# Bug: Segments orders instead of customers -> one customer can land in both segments
# Bug (vi): Phân khúc theo đơn thay vì theo khách -> một khách có thể nằm ở cả hai phân khúc
import numpy as np
import pandas as pd


def solve(orders):
    o = orders.assign(segment=np.where(orders["is_subscription"], "Subscriber", "One-off"))
    c = o.groupby(["segment", "customer_id"]).agg(orders=("order_id", "count"), spend=("amount_usd", "sum")).reset_index()
    out = c.groupby("segment", as_index=False).agg(customers=("orders", "size"), avg_orders=("orders", "mean"), avg_spend=("spend", "mean"), median_spend=("spend", "median"))
    out[["avg_orders", "avg_spend", "median_spend"]] = out[["avg_orders", "avg_spend", "median_spend"]].round(2)
    return out.sort_values("segment")
