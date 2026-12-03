import numpy as np
import pandas as pd


def solve(orders):
    a = orders.sort_values("order_id")["amount"]
    rows = []
    for n in [25, 100, len(a)]:
        s = a.head(n)
        rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 2 * 1.96 * s.std() / np.sqrt(n)})
    return pd.DataFrame(rows).round(2)
