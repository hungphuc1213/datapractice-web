import numpy as np
import pandas as pd


def solve(orders):
    share = orders.groupby("seller_id")["status"].value_counts(normalize=True).unstack(fill_value=0) * 100
    share = share.reindex(columns=["delivered", "cancelled", "returned"], fill_value=0).round(1)
    share.columns = [f"{c}_pct" for c in share.columns]
    return share.reset_index()
