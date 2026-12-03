# Expected verdict: WA
# Bug: Weeks start on Sunday (W-SAT) instead of Monday
# Bug (vi): Tuần bắt đầu Chủ Nhật (W-SAT) thay vì Thứ Hai
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    d = charging_sessions.copy()
    d["city"] = d["station_id"].map(stations.set_index("station_id")["city"])
    d["week_start"] = d["start_time"].dt.to_period("W-SAT").dt.start_time
    out = d.groupby(["city", "week_start"], as_index=False).agg(sessions=("session_id", "count"), revenue=("cost_usd", "sum"))
    out["revenue"] = out["revenue"].round(2)
    out["week_start"] = out["week_start"].dt.strftime("%Y-%m-%d")
    return out.sort_values(["city", "week_start"])
