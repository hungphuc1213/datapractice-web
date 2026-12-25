# Expected verdict: WA
# Bug: Puts day 7 and day 14 into the next group
# Bug (vi): Xếp ngày thứ 7 và 14 sang nhóm sau
import numpy as np
import pandas as pd


def solve(appointments):
    d = appointments[appointments["status"] != "cancelled"].copy()
    d["lead"] = (d["visit_on"] - d["booked_on"]).dt.days
    d["lead_group"] = pd.cut(d["lead"], [0, 2, 7, 14, 1000], right=False, labels=["1) 0-1 days", "2) 2-7 days", "3) 8-14 days", "4) over 14 days"]).astype(str)
    d["missed"] = d["status"] == "no_show"
    out = d.groupby("lead_group").agg(visits=("missed", "size"), no_show_pct=("missed", "mean")).reset_index()
    out["no_show_pct"] = (out["no_show_pct"] * 100).round(1)
    for name, flag in (("with_reminder_pct", "yes"), ("without_reminder_pct", "no")):
        part = d[d["reminder"] == flag].groupby("lead_group")["missed"].mean() * 100
        out[name] = out["lead_group"].map(part).round(1)
    return out.sort_values("lead_group")
