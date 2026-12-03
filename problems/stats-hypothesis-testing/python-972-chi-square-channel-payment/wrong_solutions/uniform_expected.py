# Expected verdict: WA
# Bug: Uses the same expected count for every cell (grand total / number of cells)
# Bug (vi): Dùng cùng một số kỳ vọng cho mọi ô (tổng chung / số ô)
import numpy as np
import pandas as pd


CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


def solve(orders):
    obs = pd.crosstab(orders["channel"], orders["payment"])
    exp = obs.values.sum() / obs.size
    chi2 = float(((obs.values - exp) ** 2 / exp).sum())
    df = (obs.shape[0] - 1) * (obs.shape[1] - 1)
    crit = CRITICAL[df]
    return pd.DataFrame([{"chi2": round(chi2, 3), "df": df, "critical_value": crit, "related": "yes" if chi2 > crit else "no"}])
