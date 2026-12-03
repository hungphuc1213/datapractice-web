# Expected verdict: WA
# Bug: Keeps the alphabetical order of groupby instead of the funnel order
# Bug (vi): Giữ thứ tự bảng chữ cái của groupby thay vì thứ tự phễu
import numpy as np
import pandas as pd


def solve(events):
    users = events.groupby("event_name")["user_id"].nunique()
    out = users.rename_axis("step").reset_index(name="users")
    out["pct_of_first"] = (out["users"] / out["users"].iloc[0] * 100).round(1)
    out["pct_of_prev"] = (out["users"] / out["users"].shift(1) * 100).round(1)
    return out
