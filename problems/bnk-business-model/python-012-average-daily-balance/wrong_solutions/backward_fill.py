# Expected verdict: WA
# Bug: Fills backwards: a deposit counts before it was made
# Bug (vi): Điền ngược: tiền gửi được tính trước cả ngày gửi
import numpy as np
import pandas as pd


def solve(balance_changes):
    days = pd.date_range("2026-06-01", "2026-06-30")
    w = balance_changes.pivot(index="change_date", columns="account_id", values="balance")
    w = w.reindex(w.index.union(days)).sort_index().bfill().ffill().loc[days]
    out = pd.DataFrame({"average_balance": w.mean(), "month_end_balance": w.iloc[-1]})
    out["average_balance"] = out["average_balance"].round(0)
    out["interest"] = (out["average_balance"] * 0.024 * 30 / 365).round(0)
    out.index.name = "account_id"
    return out.reset_index().sort_values("account_id")
