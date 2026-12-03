# Expected verdict: WA
# Bug: No fill_value -> a status the seller never had is NaN instead of 0
# Bug (vi): Không có fill_value -> trạng thái chưa từng có là NaN thay vì 0
import numpy as np
import pandas as pd


def solve(orders):
    share = orders.groupby("seller_id")["status"].value_counts(normalize=True).unstack() * 100
    share = share.reindex(columns=["delivered", "cancelled", "returned"]).round(1)
    share.columns = [f"{c}_pct" for c in share.columns]
    return share.reset_index()
