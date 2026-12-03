# Expected verdict: WA
# Bug: Outer merge -> titles nobody watched appear as empty sessions
# Bug (vi): Outer merge -> nội dung không ai xem xuất hiện thành phiên rỗng
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    out = watch_sessions.merge(titles, on="title_id", how="outer")
    return out[["session_id", "user_id", "title_name", "genre", "minutes_watched"]]
