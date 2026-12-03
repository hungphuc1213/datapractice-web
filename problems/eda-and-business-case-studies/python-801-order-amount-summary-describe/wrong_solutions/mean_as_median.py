# Expected verdict: WA
# Bug: Reports the mean as the median
# Bug (vi): Báo cáo trung bình như trung vị
import numpy as np
import pandas as pd


def solve(orders):
    a = orders["amount_usd"]
    vals = [a.count(), a.mean(), a.std(), a.min(), a.quantile(0.25), a.mean(), a.quantile(0.75), a.max()]
    return pd.DataFrame({"stat": ["count", "mean", "std", "min", "p25", "median", "p75", "max"], "value": pd.Series(vals).round(2)})
