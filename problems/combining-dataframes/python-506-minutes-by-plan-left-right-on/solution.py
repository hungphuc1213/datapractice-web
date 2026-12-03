import numpy as np
import pandas as pd


def solve(watch_sessions, users):
    m = watch_sessions.merge(users, on="user_id", how="inner", validate="many_to_one")
    out = m.groupby(["plan", "country"], as_index=False).agg(viewers=("user_id", "nunique"), minutes=("minutes_watched", "sum"))
    out["minutes_per_viewer"] = (out["minutes"] / out["viewers"]).round(1)
    return out.sort_values(["plan", "country"])
