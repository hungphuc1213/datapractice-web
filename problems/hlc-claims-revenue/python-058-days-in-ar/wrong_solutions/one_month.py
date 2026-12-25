# Expected verdict: WA
# Bug: Uses the revenue of this month only: one strong month hides slow payers
# Bug (vi): Chỉ dùng doanh thu tháng này: một tháng cao che mất việc trả chậm
import numpy as np
import pandas as pd


def solve(months):
    d = months.sort_values("month").reset_index(drop=True)
    days = d["month"].dt.days_in_month
    per_day = d["net_revenue"] / days
    d["days_in_ar"] = (d["receivables_end"] / per_day).round(1)
    d["collection_pct"] = (d["cash_collected"].cumsum() / d["net_revenue"].cumsum() * 100).round(1)
    raw = d["receivables_end"] / per_day
    d["trend"] = np.select([raw.diff().isna(), raw.diff() > 0], ["", "slower"], "faster")
    return d[["month", "days_in_ar", "collection_pct", "trend"]]
