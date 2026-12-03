# Expected verdict: WA
# Bug: Uses 3 × IQR (the 'extreme outlier' fence) instead of 1.5 × IQR
# Bug (vi): Dùng 3 × IQR (hàng rào outlier cực đoan) thay vì 1.5 × IQR
import numpy as np
import pandas as pd


def solve(deliveries):
    rows = []
    for city, s in deliveries.groupby("city")["minutes"]:
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        iqr = q3 - q1
        lo, hi = q1 - 3 * iqr, q3 + 3 * iqr
        rows.append({"city": city, "q1": round(q1, 2), "q3": round(q3, 2), "iqr": round(iqr, 2),
                     "lower_fence": round(lo, 2), "upper_fence": round(hi, 2),
                     "outliers": int(((s < lo) | (s > hi)).sum())})
    return pd.DataFrame(rows).sort_values("city")
