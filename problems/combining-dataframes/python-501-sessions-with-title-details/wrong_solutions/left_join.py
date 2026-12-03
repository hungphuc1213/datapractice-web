# Expected verdict: WA
# Bug: Left merge -> sessions of removed titles stay with NaN names
# Bug (vi): Left merge -> phiên của nội dung đã gỡ vẫn còn với tên NaN
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    out = watch_sessions.merge(titles, on="title_id", how="left")
    return out[["session_id", "user_id", "title_name", "genre", "minutes_watched"]]
