# Expected verdict: WA
# Bug: Counts customers with count -> repeat customers counted several times
# Bug (vi): Đếm khách bằng count -> khách mua lại bị tính nhiều lần
import numpy as np
import pandas as pd


def solve(orders):
    out = orders.groupby("seller_id", as_index=False).agg(orders=("order_id", "count"), customers=("customer_id", "count"), avg_items=("items", "mean"), max_order=("gross_amount", "max"))
    out["avg_items"] = out["avg_items"].round(2)
    return out
