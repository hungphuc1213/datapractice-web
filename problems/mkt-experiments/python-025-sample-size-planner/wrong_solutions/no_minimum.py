# Expected verdict: WA
# Bug: Allows tests of a few days, which miss the weekend
# Bug (vi): Cho phép thử nghiệm vài ngày, bỏ lỡ cuối tuần
import numpy as np
import pandas as pd


def solve(plans):
    d = plans.copy()
    p, e = d["base_rate_pct"] / 100, d["min_effect_points"] / 100
    n = np.ceil((16 * p * (1 - p) / e**2).round(6))
    d["visitors_per_group"] = n.astype(int)
    d["days_needed"] = np.ceil(2 * n / d["visitors_per_day"]).astype(int)
    d["feasible"] = np.where(d["days_needed"] <= 42, "yes", "no")
    return d.sort_values("experiment")[["experiment", "visitors_per_group", "days_needed", "feasible"]]
