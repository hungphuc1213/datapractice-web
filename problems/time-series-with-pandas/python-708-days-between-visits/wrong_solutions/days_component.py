# Expected verdict: WA
# Bug: Uses .dt.days -> drops the hours part of the gap
# Bug (vi): Dùng .dt.days -> bỏ mất phần giờ của khoảng cách
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    prev = d.groupby("vehicle_id")["start_time"].shift(1)
    d["hours_since_prev"] = ((d["start_time"] - prev).dt.days * 24).astype(float).round(1)
    return d[["session_id", "vehicle_id", "hours_since_prev"]]
