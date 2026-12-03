# Expected verdict: WA
# Bug: Inner merge -> titles nobody watched disappear
# Bug (vi): Inner merge -> nội dung không ai xem biến mất
import numpy as np
import pandas as pd


def solve(titles, watch_sessions):
    agg = watch_sessions.groupby("title_id", as_index=False).agg(sessions=("session_id", "count"), total_minutes=("minutes_watched", "sum"))
    out = titles[["title_id", "title_name"]].merge(agg, on="title_id", how="inner")
    return out.sort_values(["total_minutes", "title_id"], ascending=[False, True])
