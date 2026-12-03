# Expected verdict: WA
# Bug: count on the boolean counts every row -> share is always 100
# Bug (vi): count trên boolean đếm mọi dòng -> tỉ trọng luôn là 100
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    d = charging_sessions.assign(is_peak=charging_sessions["start_time"].dt.hour.between(17, 20))
    agg = d.groupby("station_id").agg(sessions=("session_id", "count"), peak_sessions=("is_peak", "count"))
    out = stations[["station_id", "city"]].merge(agg, on="station_id", how="left")
    out[["sessions", "peak_sessions"]] = out[["sessions", "peak_sessions"]].fillna(0).astype(int)
    out["peak_share_pct"] = np.where(out["sessions"] > 0, out["peak_sessions"] / out["sessions"].replace(0, 1) * 100, 0.0).round(1)
    return out.sort_values(["peak_share_pct", "station_id"], ascending=[False, True])
