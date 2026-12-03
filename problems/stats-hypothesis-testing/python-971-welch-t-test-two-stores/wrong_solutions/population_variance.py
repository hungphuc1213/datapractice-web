# Expected verdict: WA
# Bug: Uses population variances (ddof=0) in the t statistic
# Bug (vi): Dùng phương sai tổng thể (ddof=0) trong thống kê t
import numpy as np
import pandas as pd


def solve(orders):
    a = orders.loc[orders["store"] == "A", "amount"]
    b = orders.loc[orders["store"] == "B", "amount"]
    va, vb = a.var(ddof=0) / len(a), b.var(ddof=0) / len(b)
    t = (a.mean() - b.mean()) / np.sqrt(va + vb)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    return pd.DataFrame(
        {
            "n_a": [len(a)],
            "n_b": [len(b)],
            "mean_a": [round(a.mean(), 2)],
            "mean_b": [round(b.mean(), 2)],
            "t_stat": [round(t, 3)],
            "df": [round(df, 1)],
            "significant": ["yes" if abs(t) > 1.96 else "no"],
        }
    )
