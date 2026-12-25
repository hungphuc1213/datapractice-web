# Expected verdict: WA
# Bug: Divides by P(a) only: that is the confidence, not the lift
# Bug (vi): Chỉ chia cho P(a): đó là confidence, không phải lift
import numpy as np
import pandas as pd


def solve(order_items):
    items = order_items.drop_duplicates()
    n = items["order_id"].nunique()
    orders = items.groupby("product")["order_id"].nunique()
    pairs = items.merge(items, on="order_id", suffixes=("_a", "_b"))
    pairs = pairs[pairs["product_a"] < pairs["product_b"]]
    out = pairs.groupby(["product_a", "product_b"]).size().reset_index(name="orders_together")
    out = out[out["orders_together"] >= 3]
    p_ab = out["orders_together"] / n
    a = out["product_a"].map(orders)
    b = out["product_b"].map(orders)
    out["confidence_pct"] = (out["orders_together"] / a * 100).round(2)
    out["lift"] = (p_ab / (a / n)).round(3)
    return out.sort_values(["lift", "product_a", "product_b"], ascending=[False, True, True])
