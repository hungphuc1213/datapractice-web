# Expected verdict: WA
# Bug: value_counts without normalize -> counts instead of percentages
# Bug (vi): value_counts không có normalize -> ra số đếm thay vì phần trăm
import numpy as np
import pandas as pd


def solve(orders):
    share = orders.groupby("seller_id")["status"].value_counts().unstack(fill_value=0)
    share = share.reindex(columns=["delivered", "cancelled", "returned"], fill_value=0)
    share.columns = [f"{c}_pct" for c in share.columns]
    return share.reset_index()
