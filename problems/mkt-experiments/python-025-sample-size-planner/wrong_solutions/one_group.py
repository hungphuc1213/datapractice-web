# Expected verdict: WA
# Bug: Fills only one of the two groups
# Bug (vi): Chỉ tính đủ người cho một trong hai nhóm
import numpy as np
import pandas as pd


def solve(plans):
    d = plans.copy()
    p, e = d["base_rate_pct"] / 100, d["min_effect_points"] / 100
    n = np.ceil((16 * p * (1 - p) / e**2).round(6))
    d["visitors_per_group"] = n.astype(int)
    d["days_needed"] = np.maximum(np.ceil(n / d["visitors_per_day"]), 14).astype(int)
    d["feasible"] = np.where(d["days_needed"] <= 42, "yes", "no")
    return d.sort_values("experiment")[["experiment", "visitors_per_group", "days_needed", "feasible"]]
