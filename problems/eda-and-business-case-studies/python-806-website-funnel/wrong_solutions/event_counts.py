# Expected verdict: WA
# Bug: Counts events instead of distinct users
# Bug (vi): Đếm sự kiện thay vì người dùng khác nhau
import numpy as np
import pandas as pd


def solve(events):
    steps = ["view_product", "add_to_cart", "begin_checkout", "purchase"]
    users = events["event_name"].value_counts().reindex(steps, fill_value=0)
    out = pd.DataFrame({"step": steps, "users": users.values})
    out["pct_of_first"] = (out["users"] / out["users"].iloc[0] * 100).round(1)
    out["pct_of_prev"] = (out["users"] / out["users"].shift(1) * 100).round(1)
    return out
