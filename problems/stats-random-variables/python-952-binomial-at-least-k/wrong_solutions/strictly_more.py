# Expected verdict: WA
# Bug: Off by one: computes P(X > target) (sums i ≤ target)
# Bug (vi): Lệch một: tính P(X > target) (cộng i ≤ target)
import numpy as np
import pandas as pd


import math


def solve(campaigns):
    rows = []
    for _, r in campaigns.iterrows():
        n, p, k = int(r["visits"]), float(r["conv_rate"]), int(r["target"])
        below = sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
        rows.append({"campaign": r["campaign"], "expected_conversions": round(n * p, 2), "p_at_least_target": round(1 - below, 4)})
    return pd.DataFrame(rows).sort_values(["p_at_least_target", "campaign"], ascending=[False, True])
