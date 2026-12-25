# Expected verdict: WA
# Bug: Uses the whole revenue and forgets hosting and support
# Bug (vi): Dùng toàn bộ doanh thu, quên chi phí hosting và hỗ trợ
import numpy as np
import pandas as pd


def solve(channels):
    d = channels.copy()
    d["cac"] = d["spend"] / d["new_customers"].where(d["new_customers"] > 0)
    profit = d["arpa"]
    d["payback_months"] = d["cac"] / profit
    d["ltv"] = profit / (d["monthly_churn_pct"] / 100)
    d["ltv_cac"] = d["ltv"] / d["cac"]
    d["advice"] = np.select([d["cac"].isna(), (d["ltv_cac"] >= 3) & (d["payback_months"] <= 12), d["ltv_cac"] < 1], ["No customers yet", "Invest more", "Stop"], "Improve first")
    d["cac"] = d["cac"].round(0)
    d["ltv"] = d["ltv"].round(0)
    d["payback_months"] = d["payback_months"].round(1)
    d["ltv_cac"] = d["ltv_cac"].round(2)
    return d[["channel", "cac", "payback_months", "ltv", "ltv_cac", "advice"]].sort_values("channel")
