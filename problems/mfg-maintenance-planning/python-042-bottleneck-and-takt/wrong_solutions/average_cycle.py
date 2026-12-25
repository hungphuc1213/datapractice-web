# Expected verdict: WA
# Bug: Calculates the capacity with the average of the stations
# Bug (vi): Tính công suất bằng trung bình các trạm
import numpy as np
import pandas as pd


def solve(stations, demand):
    s = stations.copy()
    s["effective"] = s["cycle_s"] / s["workplaces"]
    b = s.sort_values(["effective", "station"], ascending=[False, True]).drop_duplicates("line").set_index("line")
    d = demand.set_index("line")
    sec = d["available_min"] * 60
    d["takt_s"] = (sec / d["units_per_day"]).round(1)
    d["bottleneck"] = b["station"]
    d["capacity"] = np.floor((sec / s.groupby("line")["effective"].mean()).round(6)).astype(int)
    d["missing_units"] = (d["units_per_day"] - d["capacity"]).clip(lower=0)
    return d.reset_index().sort_values("line")[["line", "takt_s", "bottleneck", "capacity", "missing_units"]]
