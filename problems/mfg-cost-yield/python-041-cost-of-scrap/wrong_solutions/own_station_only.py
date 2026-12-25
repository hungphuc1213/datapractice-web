# Expected verdict: WA
# Bug: Counts only the cost added by the station itself
# Bug (vi): Chỉ tính chi phí do chính trạm đó thêm vào
import numpy as np
import pandas as pd


def solve(stations, scrapped):
    s = stations.sort_values("step_no").copy()
    s["cost_per_frame"] = (s["material_cost"] + s["work_cost"])
    n = scrapped["station"].value_counts()
    s["frames"] = s["station"].map(n).fillna(0).astype(int)
    s["scrap_cost"] = s["frames"] * s["cost_per_frame"]
    s["cost_share_pct"] = (s["scrap_cost"] / s["scrap_cost"].sum() * 100).round(1)
    return s[["station", "frames", "cost_per_frame", "scrap_cost", "cost_share_pct"]]
