# Expected verdict: WA
# Bug: Every falling account is urgent: the team cannot call them all
# Bug (vi): Tài khoản giảm nào cũng khẩn cấp: đội không gọi xuể
import numpy as np
import pandas as pd


def solve(accounts, weekly_usage):
    cut = pd.Timestamp("2026-06-01")
    recent = weekly_usage[weekly_usage["week_start"] >= cut].groupby("account")["actions"].sum()
    before = weekly_usage[weekly_usage["week_start"] < cut].groupby("account")["actions"].sum()
    d = accounts.copy()
    d["before"] = d["account"].map(before).fillna(0)
    d["recent"] = d["account"].map(recent).fillna(0)
    change = d["recent"] / d["before"].where(d["before"] > 0) - 1
    d["change_pct"] = (change * 100).round(1)
    d["days_to_renewal"] = (d["renewal_date"] - pd.Timestamp("2026-06-30")).dt.days
    falling = change <= -0.4
    d["risk"] = np.select([falling, falling], ["Call this week", "Watch"], "OK")
    d["mrr_at_risk"] = d["mrr"].where(falling, 0)
    return d.sort_values(["mrr_at_risk", "account"], ascending=[False, True])[["account", "before", "recent", "change_pct", "days_to_renewal", "risk", "mrr_at_risk"]]
