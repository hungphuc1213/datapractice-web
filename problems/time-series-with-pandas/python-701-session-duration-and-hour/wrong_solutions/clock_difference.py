# Expected verdict: WA
# Bug: Compares clock times only -> sessions crossing midnight get negative durations
# Bug (vi): Chỉ so giờ đồng hồ -> phiên qua nửa đêm có thời lượng âm
import numpy as np
import pandas as pd


def solve(charging_sessions):
    out = charging_sessions[["session_id"]].copy()
    s, e = charging_sessions["start_time"], charging_sessions["end_time"]
    out["duration_min"] = (e.dt.hour * 60 + e.dt.minute) - (s.dt.hour * 60 + s.dt.minute)
    out["start_hour"] = s.dt.hour
    out["weekday"] = s.dt.day_name()
    return out
