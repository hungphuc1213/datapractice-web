# Expected verdict: WA
# Bug: Forgets * 100 on pct_change
# Bug (vi): Quên * 100 cho pct_change
import numpy as np
import pandas as pd


def solve(charging_sessions):
    rev = charging_sessions.groupby(charging_sessions["start_time"].dt.normalize())["cost_usd"].sum()
    out = pd.DataFrame({"revenue": rev, "prev_revenue": rev.shift(1), "change": rev.diff(), "change_pct": rev.pct_change()})
    out[["revenue", "prev_revenue", "change"]] = out[["revenue", "prev_revenue", "change"]].round(2)
    out["change_pct"] = out["change_pct"].round(1)
    out = out.reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "revenue", "prev_revenue", "change", "change_pct"]]
