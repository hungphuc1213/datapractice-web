import numpy as np
import pandas as pd


def solve(watch_sessions, ratings):
    watched = watch_sessions.groupby(["user_id", "title_id"], as_index=False)["minutes_watched"].sum()
    out = ratings.merge(watched, on=["user_id", "title_id"], how="left")
    out["minutes"] = out["minutes_watched"].fillna(0).astype(int)
    return out[["user_id", "title_id", "rating", "minutes"]]
