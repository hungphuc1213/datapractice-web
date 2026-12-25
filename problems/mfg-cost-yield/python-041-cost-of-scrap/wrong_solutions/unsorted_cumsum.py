# Expected verdict: WA
# Bug: Accumulates in the order of the file, not of the process
# Bug (vi): Cộng dồn theo thứ tự trong file, không theo quy trình
import numpy as np
import pandas as pd


def solve(stations, scrapped):
    s = stations.copy()
    s["cost_per_frame"] = (s["material_cost"] + s["work_cost"]).cumsum()
    n = scrapped["station"].value_counts()
    s["frames"] = s["station"].map(n).fillna(0).astype(int)
    s["scrap_cost"] = s["frames"] * s["cost_per_frame"]
    s["cost_share_pct"] = (s["scrap_cost"] / s["scrap_cost"].sum() * 100).round(1)
    s = s.sort_values("step_no")
    return s[["station", "frames", "cost_per_frame", "scrap_cost", "cost_share_pct"]]
