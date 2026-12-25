# Expected verdict: WA
# Bug: Ranks by the number of patients, not by the days
# Bug (vi): Xếp hạng theo số bệnh nhân thay vì số ngày
import numpy as np
import pandas as pd


def solve(discharges):
    d = discharges.copy()
    d["days"] = (d["left_on"] - d["ready_on"]).dt.days
    late = d[d["days"] > 0]
    out = late.groupby("reason").agg(patients=("stay_id", "size"), blocked_days=("days", "sum"), avg_delay=("days", "mean")).reset_index()
    out["avg_delay"] = out["avg_delay"].round(1)
    out = out.sort_values(["blocked_days", "reason"], ascending=[False, True])
    out["share_pct"] = (out["patients"] / out["patients"].sum() * 100).round(1)
    out["beds_blocked"] = (out["blocked_days"] / 30).round(2)
    return out
