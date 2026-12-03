# Expected verdict: WA
# Bug: Sums items instead of averaging
# Bug (vi): Cộng items thay vì tính trung bình
import numpy as np
import pandas as pd


def solve(orders):
    out = orders.groupby("seller_id", as_index=False).agg(orders=("order_id", "count"), customers=("customer_id", "nunique"), avg_items=("items", "sum"), max_order=("gross_amount", "max"))
    return out
