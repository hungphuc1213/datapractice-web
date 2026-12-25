# Expected verdict: WA
# Bug: Averages the step yields instead of multiplying them
# Bug (vi): Lấy trung bình yield thay vì nhân
import numpy as np
import pandas as pd


def solve(steps, orders):
    s = steps.sort_values(["product", "step_no"]).copy()
    s["y"] = s["good"] / s["started"]
    total = s.groupby("product")["y"].mean()
    worst = s.loc[s.groupby("product")["y"].idxmin()].set_index("product")["step"]
    o = orders.set_index("product")
    o["total_yield_pct"] = (total * 100).round(2)
    o["units_to_start"] = np.ceil((o["units_needed"] / total).round(6)).astype(int)
    o["expected_scrap"] = o["units_to_start"] - o["units_needed"]
    o["weakest_step"] = worst
    return o.reset_index().sort_values("product")
