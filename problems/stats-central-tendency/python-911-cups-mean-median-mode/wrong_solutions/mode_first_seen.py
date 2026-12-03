# Expected verdict: WA
# Bug: Takes the first value of `value_counts()` as the mode -> on ties it is not the smallest value
# Bug (vi): Lấy giá trị đầu tiên của `value_counts()` làm mode -> khi bằng nhau thì không phải giá trị nhỏ nhất
import numpy as np
import pandas as pd


def solve(daily_sales):
    g = daily_sales.groupby("store")["cups"]
    out = pd.DataFrame(
        {
            "mean_cups": g.mean().round(2),
            "median_cups": g.median(),
            "mode_cups": g.agg(lambda s: s.value_counts().index[0]),
        }
    ).reset_index()
    return out.sort_values("store")
