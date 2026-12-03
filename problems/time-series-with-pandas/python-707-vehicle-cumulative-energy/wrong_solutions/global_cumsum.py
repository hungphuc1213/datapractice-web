# Expected verdict: WA
# Bug: cumsum without groupby -> the total keeps running across vehicles
# Bug (vi): cumsum không groupby -> tổng tiếp tục cộng qua các xe
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    d["visit_no"] = d.groupby("vehicle_id").cumcount() + 1
    d["cumulative_kwh"] = d["energy_kwh"].cumsum().round(2)
    return d[["session_id", "vehicle_id", "visit_no", "cumulative_kwh"]]
