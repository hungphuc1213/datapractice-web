# Expected verdict: WA
# Bug: Computes P(X ≥ capacity): a kitchen that receives exactly its capacity is not overloaded
# Bug (vi): Tính P(X ≥ capacity): bếp nhận đúng bằng năng lực thì chưa quá tải
import numpy as np
import pandas as pd


import math


def solve(kitchens):
    rows = []
    for _, r in kitchens.iterrows():
        lam, c = float(r["avg_orders_per_hour"]), int(r["capacity_per_hour"])
        p = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(c))
        rows.append({"kitchen": r["kitchen"], "p_overload": round(p, 4), "overloaded_hours_per_week": round(p * 84, 1)})
    return pd.DataFrame(rows).sort_values(["p_overload", "kitchen"], ascending=[False, True])
