# Expected verdict: WA
# Bug: Calculates the gap without separating the machines
# Bug (vi): Tính gap mà không tách từng máy
import numpy as np
import pandas as pd


def solve(unit_log):
    d = unit_log.sort_values("finished_at")
    gap = d["finished_at"].diff().dt.total_seconds()
    d["short"] = (gap > 120) & (gap <= 300)
    d["long"] = gap > 300
    d["short_s"] = (gap - 60).where(d["short"], 0)
    d["long_s"] = (gap - 60).where(d["long"], 0)
    g = d.groupby("machine").agg(units=("short", "size"), short_stops=("short", "sum"), short_min=("short_s", "sum"), long_stops=("long", "sum"), long_min=("long_s", "sum"))
    g[["short_min", "long_min"]] = (g[["short_min", "long_min"]] / 60).round(1)
    return g.reset_index().sort_values("machine")
