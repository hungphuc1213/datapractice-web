import numpy as np
import pandas as pd


def solve(events):
    steps = ["view_product", "add_to_cart", "begin_checkout", "purchase"]
    users = events.groupby("event_name")["user_id"].nunique().reindex(steps, fill_value=0)
    out = pd.DataFrame({"step": steps, "users": users.values})
    out["pct_of_first"] = (out["users"] / out["users"].iloc[0] * 100).round(1)
    out["pct_of_prev"] = (out["users"] / out["users"].shift(1) * 100).round(1)
    return out
