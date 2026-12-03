# Expected verdict: WA
# Bug: Uses the plain average of monthly AOVs as the weighted AOV -> months with few orders count as much as busy months
# Bug (vi): Dùng trung bình cộng AOV các tháng làm AOV có trọng số -> tháng ít đơn được tính nặng ngang tháng nhiều đơn
import numpy as np
import pandas as pd


def solve(channel_months):
    g = channel_months.groupby("channel", as_index=False)["aov"].mean()
    g["simple_avg_aov"] = g["aov"].round(2)
    g["weighted_aov"] = g["aov"].round(2)
    return g[["channel", "simple_avg_aov", "weighted_aov"]].sort_values("weighted_aov", ascending=False)
