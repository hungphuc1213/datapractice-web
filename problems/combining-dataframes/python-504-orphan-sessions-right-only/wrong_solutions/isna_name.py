# Expected verdict: WA
# Bug: Looks for missing names after an inner merge -> orphans were already dropped
# Bug (vi): Tìm tên thiếu sau inner merge -> các phiên mồ côi đã bị loại từ trước
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    m = watch_sessions.merge(titles, on="title_id", how="inner")
    return m.loc[m["title_name"].isna(), ["session_id", "title_id", "minutes_watched"]]
