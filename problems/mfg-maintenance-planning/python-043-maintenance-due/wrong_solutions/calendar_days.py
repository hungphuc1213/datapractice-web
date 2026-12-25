# Expected verdict: WA
# Bug: Compares days with an interval in hours
# Bug (vi): So số ngày với chu kỳ tính bằng giờ
import numpy as np
import pandas as pd


def solve(machines, jobs):
    today = pd.Timestamp("2026-06-30")
    last = jobs[jobs["kind"] == "service"].groupby("machine")["job_date"].max()
    d = machines.copy()
    d["last_service"] = d["machine"].map(last)
    d["hours_since"] = (today - d["last_service"]).dt.days
    d["used_pct"] = (d["hours_since"] / d["interval_hours"] * 100).round(1)
    d["status"] = np.select([d["hours_since"] >= d["interval_hours"], d["hours_since"] >= 0.8 * d["interval_hours"]], ["Overdue", "Plan now"], "OK")
    return d.sort_values(["used_pct", "machine"], ascending=[False, True])[["machine", "last_service", "hours_since", "used_pct", "status"]]
