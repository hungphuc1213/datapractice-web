import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    d["visit_no"] = d.groupby("vehicle_id").cumcount() + 1
    d["cumulative_kwh"] = d.groupby("vehicle_id")["energy_kwh"].cumsum().round(2)
    return d[["session_id", "vehicle_id", "visit_no", "cumulative_kwh"]]
