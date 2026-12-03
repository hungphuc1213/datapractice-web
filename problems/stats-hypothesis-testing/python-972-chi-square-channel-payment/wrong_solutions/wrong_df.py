# Expected verdict: WA
# Bug: Takes df = number of cells − 1 (and the critical value of that df)
# Bug (vi): Lấy df = số ô − 1 (và giá trị tới hạn của df đó)
import numpy as np
import pandas as pd


CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


def solve(orders):
    obs = pd.crosstab(orders["channel"], orders["payment"])
    n = obs.values.sum()
    exp = np.outer(obs.sum(axis=1), obs.sum(axis=0)) / n
    chi2 = float(((obs.values - exp) ** 2 / exp).sum())
    df = obs.size - 1
    crit = CRITICAL[df]
    return pd.DataFrame([{"chi2": round(chi2, 3), "df": df, "critical_value": crit, "related": "yes" if chi2 > crit else "no"}])
