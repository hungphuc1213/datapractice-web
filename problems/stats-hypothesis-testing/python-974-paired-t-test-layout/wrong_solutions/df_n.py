# Expected verdict: WA
# Bug: Uses df = n instead of n − 1
# Bug (vi): Dùng df = n thay vì n − 1
import numpy as np
import pandas as pd


T_CRIT = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
          16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093}


def solve(store_baskets):
    d = store_baskets["basket_after_k"] - store_baskets["basket_before_k"]
    n = len(d)
    t = d.mean() / (d.std() / np.sqrt(n))
    crit = T_CRIT[n]
    return pd.DataFrame([{
        "mean_diff": round(d.mean(), 2),
        "t_stat": round(t, 3),
        "df": n,
        "critical_value": crit,
        "significant": "yes" if abs(t) > crit else "no",
    }])
