# Expected verdict: WA
# Bug: Lets a repair reset the counter, so overdue machines look fine
# Bug (vi): Để lần sửa chữa đặt lại bộ đếm nên máy quá hạn trông vẫn ổn
import numpy as np
import pandas as pd


def solve(machines, jobs):
    today = pd.Timestamp("2026-06-30")
    last = jobs.groupby("machine")["job_date"].max()
    d = machines.copy()
    d["last_service"] = d["machine"].map(last)
    d["hours_since"] = (today - d["last_service"]).dt.days * d["hours_per_day"]
    d["used_pct"] = (d["hours_since"] / d["interval_hours"] * 100).round(1)
    d["status"] = np.select([d["hours_since"] >= d["interval_hours"], d["hours_since"] >= 0.8 * d["interval_hours"]], ["Overdue", "Plan now"], "OK")
    return d.sort_values(["used_pct", "machine"], ascending=[False, True])[["machine", "last_service", "hours_since", "used_pct", "status"]]
