# Expected verdict: WA
# Bug: Uses the population std (ddof=0) instead of the sample std
# Bug (vi): Dùng độ lệch chuẩn tổng thể (ddof=0) thay vì độ lệch chuẩn mẫu
import numpy as np
import pandas as pd


def solve(orders):
    a = orders["amount_usd"]
    vals = [a.count(), a.mean(), a.std(ddof=0), a.min(), a.quantile(0.25), a.median(), a.quantile(0.75), a.max()]
    return pd.DataFrame({"stat": ["count", "mean", "std", "min", "p25", "median", "p75", "max"], "value": pd.Series(vals).round(2)})
