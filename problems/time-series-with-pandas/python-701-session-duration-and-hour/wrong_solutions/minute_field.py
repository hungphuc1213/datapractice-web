# Expected verdict: WA
# Bug: Subtracts the minute fields -> ignores hours and days
# Bug (vi): Trừ trường phút -> bỏ qua giờ và ngày
import numpy as np
import pandas as pd


def solve(charging_sessions):
    out = charging_sessions[["session_id"]].copy()
    out["duration_min"] = charging_sessions["end_time"].dt.minute - charging_sessions["start_time"].dt.minute
    out["start_hour"] = charging_sessions["start_time"].dt.hour
    out["weekday"] = charging_sessions["start_time"].dt.day_name()
    return out
