# Expected verdict: WA
# Bug: Keeps _merge == 'both' -> the opposite set
# Bug (vi): Giữ _merge == 'both' -> ra tập ngược lại
import numpy as np
import pandas as pd


def solve(users, watch_sessions):
    watched = watch_sessions[["user_id"]].drop_duplicates()
    m = users.merge(watched, on="user_id", how="left", indicator=True)
    return m.loc[m["_merge"] == "both", ["user_id", "country", "plan"]]
