# Expected verdict: WA
# Bug: cumcount starts at 0 -> visit_no off by one
# Bug (vi): cumcount bắt đầu từ 0 -> visit_no lệch một
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    d["visit_no"] = d.groupby("vehicle_id").cumcount()
    d["cumulative_kwh"] = d.groupby("vehicle_id")["energy_kwh"].cumsum().round(2)
    return d[["session_id", "vehicle_id", "visit_no", "cumulative_kwh"]]
