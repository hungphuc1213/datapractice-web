# Expected verdict: WA
# Bug: Forgets the work that went into the frame
# Bug (vi): Quên phần công đã bỏ vào khung
import numpy as np
import pandas as pd


def solve(stations, scrapped):
    s = stations.sort_values("step_no").copy()
    s["cost_per_frame"] = (s["material_cost"] + 0 * s["work_cost"]).cumsum()
    n = scrapped["station"].value_counts()
    s["frames"] = s["station"].map(n).fillna(0).astype(int)
    s["scrap_cost"] = s["frames"] * s["cost_per_frame"]
    s["cost_share_pct"] = (s["scrap_cost"] / s["scrap_cost"].sum() * 100).round(1)
    return s[["station", "frames", "cost_per_frame", "scrap_cost", "cost_share_pct"]]
