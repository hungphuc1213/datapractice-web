# Expected verdict: WA
# Bug: Uses the last logged event instead of the first
# Bug (vi): Dùng sự kiện ghi sau cùng thay vì đầu tiên
import numpy as np
import pandas as pd


def solve(signups, events):
    first = events[events["event"] == "first_report"].groupby("user_id")["event_at"].max()
    d = signups.copy()
    d["hours"] = (d["user_id"].map(first) - d["signed_up_at"]).dt.total_seconds() / 3600
    d["day1"] = d["hours"] <= 24
    out = d.groupby("company_size").agg(users=("user_id", "size"), reached=("hours", "count"), median_hours=("hours", "median"), within_24h_pct=("day1", "mean"))
    out["reached_pct"] = (out["reached"] / out["users"] * 100).round(1)
    out["median_hours"] = out["median_hours"].round(1)
    out["within_24h_pct"] = (out["within_24h_pct"] * 100).round(1)
    return out.reset_index()[["company_size", "users", "reached_pct", "median_hours", "within_24h_pct"]].sort_values("company_size")
