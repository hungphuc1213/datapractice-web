# Expected verdict: WA
# Bug: Divides by every subscriber of the segment, including those who never watched
# Bug (vi): Chia cho mọi thuê bao của nhóm, kể cả người chưa từng xem
import numpy as np
import pandas as pd


def solve(watch_sessions, users):
    m = watch_sessions.merge(users, on="user_id", how="inner")
    out = m.groupby(["plan", "country"], as_index=False).agg(minutes=("minutes_watched", "sum"))
    base = users.groupby(["plan", "country"], as_index=False).agg(viewers=("user_id", "count"))
    out = out.merge(base, on=["plan", "country"])
    out["minutes_per_viewer"] = (out["minutes"] / out["viewers"]).round(1)
    return out[["plan", "country", "viewers", "minutes", "minutes_per_viewer"]].sort_values(["plan", "country"])
