import numpy as np
import pandas as pd


def solve(users, watch_sessions):
    watched = watch_sessions[["user_id"]].drop_duplicates()
    m = users.merge(watched, on="user_id", how="left", indicator=True)
    return m.loc[m["_merge"] == "left_only", ["user_id", "country", "plan"]]
