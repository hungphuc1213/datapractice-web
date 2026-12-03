# Expected verdict: WA
# Bug: Regresses budget on revenue (x and y swapped) -> the slope answers a different question
# Bug (vi): Hồi quy ngân sách theo doanh thu (đổi chỗ x và y) -> độ dốc trả lời một câu hỏi khác
import numpy as np
import pandas as pd


def solve(monthly, plan):
    x, y = monthly["revenue"], monthly["budget"]
    slope = x.cov(y) / x.var()
    intercept = y.mean() - slope * x.mean()
    r2 = x.corr(y) ** 2
    forecast = intercept + slope * plan["next_budget"].iloc[0]
    return pd.DataFrame(
        {"slope": [round(slope, 4)], "intercept": [round(intercept, 2)], "r_squared": [round(r2, 4)], "forecast": [round(forecast, 2)]}
    )
