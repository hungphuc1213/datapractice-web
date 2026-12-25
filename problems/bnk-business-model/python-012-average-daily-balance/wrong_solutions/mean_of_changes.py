# Expected verdict: WA
# Bug: Averages the rows that exist, so a balance held 20 days weighs as much as one held 1 day
# Bug (vi): Lấy trung bình các dòng có sẵn nên số dư giữ 20 ngày nặng bằng số dư giữ 1 ngày
import numpy as np
import pandas as pd


def solve(balance_changes):
    b = balance_changes.sort_values("change_date")
    g = b.groupby("account_id")["balance"]
    out = pd.DataFrame({"average_balance": g.mean().round(0), "month_end_balance": g.last()})
    out["interest"] = (out["average_balance"] * 0.024 * 30 / 365).round(0)
    return out.reset_index()
