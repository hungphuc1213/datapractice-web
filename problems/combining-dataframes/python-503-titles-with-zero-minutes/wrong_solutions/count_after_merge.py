# Expected verdict: WA
# Bug: Counts rows after a left merge with size -> unwatched titles get 1 session
# Bug (vi): Đếm dòng sau left merge bằng size -> nội dung không ai xem được 1 phiên
import numpy as np
import pandas as pd


def solve(titles, watch_sessions):
    m = titles[["title_id", "title_name"]].merge(watch_sessions, on="title_id", how="left")
    out = m.groupby(["title_id", "title_name"], as_index=False).agg(sessions=("title_id", "size"), total_minutes=("minutes_watched", "sum"))
    out["total_minutes"] = out["total_minutes"].astype(int)
    return out.sort_values(["total_minutes", "title_id"], ascending=[False, True])
