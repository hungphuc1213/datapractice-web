# Expected verdict: WA
# Bug: Computes P(X = target) instead of P(X ≥ target)
# Bug (vi): Tính P(X = target) thay vì P(X ≥ target)
import numpy as np
import pandas as pd


import math


def solve(campaigns):
    rows = []
    for _, r in campaigns.iterrows():
        n, p, k = int(r["visits"]), float(r["conv_rate"]), int(r["target"])
        rows.append({"campaign": r["campaign"], "expected_conversions": round(n * p, 2),
                     "p_at_least_target": round(math.comb(n, k) * p ** k * (1 - p) ** (n - k), 4)})
    return pd.DataFrame(rows).sort_values(["p_at_least_target", "campaign"], ascending=[False, True])
