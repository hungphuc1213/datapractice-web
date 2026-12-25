# Expected verdict: WA
# Bug: Counts cancelled appointments as expected visits
# Bug (vi): Tính lịch đã hủy là lượt khám dự kiến
import numpy as np
import pandas as pd


def solve(appointments):
    d = appointments.copy()
    d["lead"] = (d["visit_on"] - d["booked_on"]).dt.days
    d["lead_group"] = pd.cut(d["lead"], [-1, 1, 7, 14, 1000], labels=["1) 0-1 days", "2) 2-7 days", "3) 8-14 days", "4) over 14 days"]).astype(str)
    d["missed"] = d["status"] == "no_show"
    out = d.groupby("lead_group").agg(visits=("missed", "size"), no_show_pct=("missed", "mean")).reset_index()
    out["no_show_pct"] = (out["no_show_pct"] * 100).round(1)
    for name, flag in (("with_reminder_pct", "yes"), ("without_reminder_pct", "no")):
        part = d[d["reminder"] == flag].groupby("lead_group")["missed"].mean() * 100
        out[name] = out["lead_group"].map(part).round(1)
    return out.sort_values("lead_group")
