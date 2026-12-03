# Expected verdict: WA
# Bug: Uses n_A + n_B − 2 degrees of freedom (Student's test) instead of the Welch formula
# Bug (vi): Dùng bậc tự do n_A + n_B − 2 (kiểm định Student) thay vì công thức Welch
import numpy as np
import pandas as pd


def solve(orders):
    a = orders.loc[orders["store"] == "A", "amount"]
    b = orders.loc[orders["store"] == "B", "amount"]
    va, vb = a.var() / len(a), b.var() / len(b)
    t = (a.mean() - b.mean()) / np.sqrt(va + vb)
    return pd.DataFrame(
        {
            "n_a": [len(a)],
            "n_b": [len(b)],
            "mean_a": [round(a.mean(), 2)],
            "mean_b": [round(b.mean(), 2)],
            "t_stat": [round(t, 3)],
            "df": [float(len(a) + len(b) - 2)],
            "significant": ["yes" if abs(t) > 1.96 else "no"],
        }
    )
