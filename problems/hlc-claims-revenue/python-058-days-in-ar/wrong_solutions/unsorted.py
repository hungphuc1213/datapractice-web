# Expected verdict: WA
# Bug: Rolls over unsorted months
# Bug (vi): Tính cửa sổ trượt trên các tháng chưa sắp xếp
import numpy as np
import pandas as pd


def solve(months):
    d = months.reset_index(drop=True)
    days = d["month"].dt.days_in_month
    per_day = d["net_revenue"].rolling(3).sum() / days.rolling(3).sum()
    d["days_in_ar"] = (d["receivables_end"] / per_day).round(1)
    d["collection_pct"] = (d["cash_collected"].cumsum() / d["net_revenue"].cumsum() * 100).round(1)
    raw = d["receivables_end"] / per_day
    d["trend"] = np.select([raw.diff().isna(), raw.diff() > 0], ["", "slower"], "faster")
    return d[["month", "days_in_ar", "collection_pct", "trend"]]
