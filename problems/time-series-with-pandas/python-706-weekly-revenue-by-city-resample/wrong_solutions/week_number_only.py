# Expected verdict: WA
# Bug: Off-by-one in the Monday arithmetic -> labels the Sunday before
# Bug (vi): Lệch một ngày khi tính Thứ Hai -> gắn nhãn Chủ Nhật trước đó
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    d = charging_sessions.copy()
    d["city"] = d["station_id"].map(stations.set_index("station_id")["city"])
    d["week_start"] = d["start_time"].dt.normalize() - pd.to_timedelta(d["start_time"].dt.dayofweek + 1, unit="D")
    out = d.groupby(["city", "week_start"], as_index=False).agg(sessions=("session_id", "count"), revenue=("cost_usd", "sum"))
    out["revenue"] = out["revenue"].round(2)
    out["week_start"] = out["week_start"].dt.strftime("%Y-%m-%d")
    return out.sort_values(["city", "week_start"])
