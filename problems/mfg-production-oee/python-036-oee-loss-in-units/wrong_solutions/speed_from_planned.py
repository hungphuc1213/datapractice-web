# Expected verdict: WA
# Bug: Compares the output with the planned time, so downtime is counted twice
# Bug (vi): So sản lượng với thời gian kế hoạch nên dừng máy bị tính hai lần
import numpy as np
import pandas as pd


def solve(shifts):
    s = shifts.copy()
    s["possible"] = s["planned_min"] / s["ideal_cycle_min"]
    s["down"] = (s["planned_min"] - s["run_min"]) / s["ideal_cycle_min"]
    s["speed"] = s["planned_min"] / s["ideal_cycle_min"] - s["total_units"]
    s["quality"] = s["total_units"] - s["good_units"]
    g = s.groupby("line")[["possible", "down", "speed", "quality", "good_units"]].sum()
    g["oee_pct"] = (g["good_units"] / g["possible"] * 100).round(1)
    g["biggest_loss"] = g[["down", "speed", "quality"]].idxmax(axis=1).map({"down": "Downtime", "speed": "Speed", "quality": "Quality"})
    g = g.rename(columns={"down": "lost_downtime", "speed": "lost_speed", "quality": "lost_quality"}).round({"possible": 0, "lost_downtime": 0, "lost_speed": 0})
    return g.reset_index().sort_values("line")[["line", "possible", "lost_downtime", "lost_speed", "lost_quality", "oee_pct", "biggest_loss"]]
