# Expected verdict: WA
# Bug: Multiplies by 12 (one day) instead of 84 hours per week
# Bug (vi): Nhân với 12 (một ngày) thay vì 84 giờ mỗi tuần
import numpy as np
import pandas as pd


import math


def solve(kitchens):
    rows = []
    for _, r in kitchens.iterrows():
        lam, c = float(r["avg_orders_per_hour"]), int(r["capacity_per_hour"])
        p = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(c + 1))
        rows.append({"kitchen": r["kitchen"], "p_overload": round(p, 4), "overloaded_hours_per_week": round(p * 12, 1)})
    return pd.DataFrame(rows).sort_values(["p_overload", "kitchen"], ascending=[False, True])
