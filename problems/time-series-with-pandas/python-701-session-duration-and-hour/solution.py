import numpy as np
import pandas as pd


def solve(charging_sessions):
    out = charging_sessions[["session_id"]].copy()
    out["duration_min"] = ((charging_sessions["end_time"] - charging_sessions["start_time"]).dt.total_seconds() // 60).astype(int)
    out["start_hour"] = charging_sessions["start_time"].dt.hour
    out["weekday"] = charging_sessions["start_time"].dt.day_name()
    return out
