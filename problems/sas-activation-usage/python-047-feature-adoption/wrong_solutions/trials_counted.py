# Expected verdict: WA
# Bug: Counts the trials of Starter customers as adoption
# Bug (vi): Tính cả lượt dùng thử của khách Starter là adoption
import numpy as np
import pandas as pd


def solve(accounts, plan_features, usage):
    eligible = accounts.merge(plan_features, on="plan")
    used = usage.groupby(["account", "feature"], as_index=False).agg(days=("used_on", "nunique"))
    d = eligible.merge(used, on=["account", "feature"], how="outer")
    g = d.groupby("feature")
    out = pd.DataFrame({"eligible": g.size(), "adopters": g["days"].count(), "avg_days_used": g["days"].mean().round(2)})
    out["adoption_pct"] = (out["adopters"] / out["eligible"] * 100).round(1)
    out["regular_pct"] = (d["days"].ge(3).groupby(d["feature"]).sum() / out["eligible"] * 100).round(1)
    return out.reset_index()[["feature", "eligible", "adopters", "adoption_pct", "avg_days_used", "regular_pct"]].sort_values(["adoption_pct", "feature"], ascending=[False, True])
