# Expected verdict: WA
# Bug: Uses the population sd (ddof=0) for a sample
# Bug (vi): Dùng sd tổng thể (ddof=0) cho một mẫu
import numpy as np
import pandas as pd


def solve(orders):
    a = orders["amount"]
    n, mean, sd = len(a), a.mean(), a.std(ddof=0)
    se = sd / np.sqrt(n)
    out = pd.DataFrame(
        {"n": [n], "mean": [mean], "sd": [sd], "se": [se], "ci_low": [mean - 1.96 * se], "ci_high": [mean + 1.96 * se]}
    )
    return out.round(2)
