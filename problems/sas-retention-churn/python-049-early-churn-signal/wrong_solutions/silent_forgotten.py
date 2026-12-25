# Expected verdict: WA
# Bug: An account without any recent activity has no change at all, so it is reported as OK
# Bug (vi): Tài khoản không còn hoạt động thì không tính được thay đổi nên bị báo là OK
import numpy as np
import pandas as pd


def solve(accounts, weekly_usage):
    cut = pd.Timestamp("2026-06-01")
    recent = weekly_usage[weekly_usage["week_start"] >= cut].groupby("account")["actions"].sum()
    before = weekly_usage[weekly_usage["week_start"] < cut].groupby("account")["actions"].sum()
    d = accounts.copy()
    d["before"] = d["account"].map(before).fillna(0)
    d["recent"] = d["account"].map(recent)
    change = d["recent"] / d["before"].where(d["before"] > 0) - 1
    d["change_pct"] = (change * 100).round(1)
    d["days_to_renewal"] = (d["renewal_date"] - pd.Timestamp("2026-06-30")).dt.days
    falling = change <= -0.4
    d["risk"] = np.select([falling & (d["days_to_renewal"] <= 60), falling], ["Call this week", "Watch"], "OK")
    d["mrr_at_risk"] = d["mrr"].where(falling, 0)
    return d.sort_values(["mrr_at_risk", "account"], ascending=[False, True])[["account", "before", "recent", "change_pct", "days_to_renewal", "risk", "mrr_at_risk"]]
