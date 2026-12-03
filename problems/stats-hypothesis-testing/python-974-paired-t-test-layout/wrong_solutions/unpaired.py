# Expected verdict: WA
# Bug: Treats before and after as two independent groups (Welch t) instead of pairing them
# Bug (vi): Coi trước và sau là hai nhóm độc lập (Welch t) thay vì ghép cặp
import numpy as np
import pandas as pd


T_CRIT = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
          16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093}


def solve(store_baskets):
    d = store_baskets["basket_after_k"] - store_baskets["basket_before_k"]
    n = len(d)
    a, b = store_baskets['basket_after_k'], store_baskets['basket_before_k']
    t = (a.mean() - b.mean()) / np.sqrt(a.var() / n + b.var() / n)
    crit = T_CRIT[n - 1]
    return pd.DataFrame([{
        "mean_diff": round(d.mean(), 2),
        "t_stat": round(t, 3),
        "df": n - 1,
        "critical_value": crit,
        "significant": "yes" if abs(t) > crit else "no",
    }])
