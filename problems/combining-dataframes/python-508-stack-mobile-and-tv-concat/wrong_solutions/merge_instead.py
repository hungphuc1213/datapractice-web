# Expected verdict: WA
# Bug: Uses an outer merge -> rows are re-sorted by the shared columns instead of stacked in order
# Bug (vi): Dùng outer merge -> các dòng bị sắp lại theo các cột chung thay vì xếp chồng đúng thứ tự
import numpy as np
import pandas as pd


def solve(watch_sessions):
    mobile = watch_sessions[watch_sessions["device"] == "Mobile"].assign(source="mobile_team")
    tv = watch_sessions[watch_sessions["device"] == "TV"].assign(source="tv_team")
    out = mobile.merge(tv, how="outer")
    return out[["session_id", "device", "minutes_watched", "source"]]
