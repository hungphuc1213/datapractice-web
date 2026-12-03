# Expected verdict: WA
# Bug: Counts sessions instead of distinct viewers -> minutes per session, not per viewer
# Bug (vi): Đếm phiên thay vì người xem khác nhau -> ra số phút mỗi phiên, không phải mỗi người
import numpy as np
import pandas as pd


def solve(watch_sessions, users):
    m = watch_sessions.merge(users, on="user_id", how="inner")
    out = m.groupby(["plan", "country"], as_index=False).agg(viewers=("user_id", "count"), minutes=("minutes_watched", "sum"))
    out["minutes_per_viewer"] = (out["minutes"] / out["viewers"]).round(1)
    return out.sort_values(["plan", "country"])
