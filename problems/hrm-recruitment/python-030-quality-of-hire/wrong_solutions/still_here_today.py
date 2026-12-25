# Expected verdict: WA
# Bug: Asks who is still employed today: someone who left after 9 months counts as failed
# Bug (vi): Hỏi ai còn làm hôm nay: người nghỉ sau 9 tháng bị tính là không đạt
import numpy as np
import pandas as pd


def solve(hires, source_cost):
    report = pd.Timestamp("2026-06-30")
    h = hires.copy()
    six = h["start_date"] + pd.DateOffset(months=6)
    h["judged"] = six <= report
    h["stayed"] = h["judged"] & h["leave_date"].isna()
    g = h.groupby("source").agg(hires=("employee_id", "size"), judged=("judged", "sum"), stayed=("stayed", "sum"))
    out = source_cost.set_index("source").join(g)
    out["stay_rate_pct"] = (out["stayed"] / out["judged"].replace(0, np.nan) * 100).round(1)
    out["cost_per_hire"] = (out["cost"] / out["hires"]).round(0)
    return out.reset_index().sort_values("source")[["source", "hires", "judged", "stayed", "stay_rate_pct", "cost_per_hire"]]
