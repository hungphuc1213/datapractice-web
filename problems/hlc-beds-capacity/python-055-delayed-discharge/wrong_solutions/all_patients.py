# Expected verdict: WA
# Bug: Divides the delay by all patients of the ward
# Bug (vi): Chia độ trễ cho mọi bệnh nhân
import numpy as np
import pandas as pd


def solve(discharges):
    d = discharges.copy()
    d["days"] = (d["left_on"] - d["ready_on"]).dt.days
    late = d[d["days"] > 0]
    out = late.groupby("reason").agg(patients=("stay_id", "size"), blocked_days=("days", "sum"), avg_delay=("days", "mean")).reset_index()
    out["avg_delay"] = (out["blocked_days"] / len(d)).round(1)
    out = out.sort_values(["blocked_days", "reason"], ascending=[False, True])
    out["share_pct"] = (out["blocked_days"] / out["blocked_days"].sum() * 100).round(1)
    out["beds_blocked"] = (out["blocked_days"] / 30).round(2)
    return out
