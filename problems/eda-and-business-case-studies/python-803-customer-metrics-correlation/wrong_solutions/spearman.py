# Expected verdict: WA
# Bug: Spearman instead of Pearson
# Bug (vi): Dùng Spearman thay vì Pearson
import numpy as np
import pandas as pd


def solve(orders):
    c = orders.groupby("customer_id").agg(orders=("order_id", "count"), avg_amount=("amount_usd", "mean"), total_spend=("amount_usd", "sum"))
    m = c.corr(method="spearman").round(3)
    return m.rename_axis("metric").reset_index()
