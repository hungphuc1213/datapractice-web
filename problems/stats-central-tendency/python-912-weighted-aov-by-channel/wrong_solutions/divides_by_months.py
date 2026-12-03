# Expected verdict: WA
# Bug: Divides total revenue by the number of months instead of the number of orders
# Bug (vi): Chia tổng doanh thu cho số tháng thay vì cho tổng số đơn
import numpy as np
import pandas as pd


def solve(channel_months):
    df = channel_months.assign(revenue=channel_months["orders"] * channel_months["aov"])
    g = df.groupby("channel", as_index=False).agg(
        simple_avg_aov=("aov", "mean"), revenue=("revenue", "sum"), months=("month", "count")
    )
    g["weighted_aov"] = g["revenue"] / g["months"]
    out = g[["channel", "simple_avg_aov", "weighted_aov"]].round(2)
    return out.sort_values("weighted_aov", ascending=False)
