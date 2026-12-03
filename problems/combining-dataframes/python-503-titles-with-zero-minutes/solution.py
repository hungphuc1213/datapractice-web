import numpy as np
import pandas as pd


def solve(titles, watch_sessions):
    agg = watch_sessions.groupby("title_id", as_index=False).agg(sessions=("session_id", "count"), total_minutes=("minutes_watched", "sum"))
    out = titles[["title_id", "title_name"]].merge(agg, on="title_id", how="left")
    out[["sessions", "total_minutes"]] = out[["sessions", "total_minutes"]].fillna(0).astype(int)
    return out.sort_values(["total_minutes", "title_id"], ascending=[False, True])
