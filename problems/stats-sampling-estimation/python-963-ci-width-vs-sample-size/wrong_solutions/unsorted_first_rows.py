# Expected verdict: WA
# Bug: Takes the first rows as they come instead of the first orders by `order_id`
# Bug (vi): Lấy các dòng đầu theo thứ tự trong bảng thay vì các đơn đầu theo `order_id`
import numpy as np
import pandas as pd


def solve(orders):
    a = orders["amount"]
    rows = []
    for n in [25, 100, len(a)]:
        s = a.head(n)
        rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 2 * 1.96 * s.std() / np.sqrt(n)})
    return pd.DataFrame(rows).round(2)
