# Expected verdict: WA
# Bug: shift without groupby -> the first session of a vehicle uses another vehicle's time
# Bug (vi): shift không groupby -> phiên đầu của một xe dùng thời gian của xe khác
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    prev = d["start_time"].shift(1)
    d["hours_since_prev"] = ((d["start_time"] - prev).dt.total_seconds() / 3600).round(1)
    return d[["session_id", "vehicle_id", "hours_since_prev"]]
