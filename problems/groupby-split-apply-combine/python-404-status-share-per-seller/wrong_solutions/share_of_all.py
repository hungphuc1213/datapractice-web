# Expected verdict: WA
# Bug: Divides by all orders of the platform instead of the seller's own orders
# Bug (vi): Chia cho tổng đơn của cả sàn thay vì đơn của chính người bán
import numpy as np
import pandas as pd


def solve(orders):
    counts = orders.groupby("seller_id")["status"].value_counts().unstack(fill_value=0)
    share = (counts / len(orders) * 100).reindex(columns=["delivered", "cancelled", "returned"], fill_value=0).round(1)
    share.columns = [f"{c}_pct" for c in share.columns]
    return share.reset_index()
