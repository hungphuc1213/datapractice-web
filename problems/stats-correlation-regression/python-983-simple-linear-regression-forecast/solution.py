import numpy as np
import pandas as pd


def solve(monthly, plan):
    x, y = monthly["budget"], monthly["revenue"]
    slope = x.cov(y) / x.var()
    intercept = y.mean() - slope * x.mean()
    r2 = x.corr(y) ** 2
    forecast = intercept + slope * plan["next_budget"].iloc[0]
    return pd.DataFrame(
        {
            "slope": [round(slope, 4)],
            "intercept": [round(intercept, 2)],
            "r_squared": [round(r2, 4)],
            "forecast": [round(forecast, 2)],
        }
    )
