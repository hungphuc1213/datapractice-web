# Expected verdict: WA
# Bug: Uses the correlation r as the slope -> forgets to rescale by sd(y) / sd(x)
# Bug (vi): Dùng hệ số tương quan r làm độ dốc -> quên nhân với sd(y) / sd(x)
import numpy as np
import pandas as pd


def solve(monthly, plan):
    x, y = monthly["budget"], monthly["revenue"]
    slope = x.corr(y)
    intercept = y.mean() - slope * x.mean()
    r2 = x.corr(y) ** 2
    forecast = intercept + slope * plan["next_budget"].iloc[0]
    return pd.DataFrame(
        {"slope": [round(slope, 4)], "intercept": [round(intercept, 2)], "r_squared": [round(r2, 4)], "forecast": [round(forecast, 2)]}
    )
