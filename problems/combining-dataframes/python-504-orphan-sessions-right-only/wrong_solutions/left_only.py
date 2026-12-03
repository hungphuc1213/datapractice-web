# Expected verdict: WA
# Bug: Keeps left_only -> titles without sessions instead of sessions without titles
# Bug (vi): Giữ left_only -> ra nội dung không có phiên xem thay vì phiên xem không có nội dung
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    m = titles[["title_id"]].merge(watch_sessions, on="title_id", how="outer", indicator=True)
    return m.loc[m["_merge"] == "left_only", ["session_id", "title_id", "minutes_watched"]]
