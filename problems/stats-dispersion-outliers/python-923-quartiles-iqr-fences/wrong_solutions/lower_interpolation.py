# Expected verdict: WA
# Bug: Takes quartiles with interpolation='lower' (an actual data value) instead of the default
# Bug (vi): Lấy tứ phân vị với interpolation='lower' (một giá trị có trong dữ liệu) thay vì mặc định
import numpy as np
import pandas as pd


def solve(deliveries):
    rows = []
    for city, s in deliveries.groupby("city")["minutes"]:
        q1, q3 = s.quantile(0.25, interpolation="lower"), s.quantile(0.75, interpolation="lower")
        iqr = q3 - q1
        lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        rows.append({"city": city, "q1": round(q1, 2), "q3": round(q3, 2), "iqr": round(iqr, 2),
                     "lower_fence": round(lo, 2), "upper_fence": round(hi, 2),
                     "outliers": int(((s < lo) | (s > hi)).sum())})
    return pd.DataFrame(rows).sort_values("city")
