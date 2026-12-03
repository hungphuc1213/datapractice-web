# Expected verdict: WA
# Bug: Reports the margin of error (1.96 × se) as the width -> forgets that the interval spans both sides of the mean
# Bug (vi): Báo cáo biên sai số (1.96 × se) làm độ rộng -> quên rằng khoảng tin cậy trải ra cả hai phía của mean
import numpy as np
import pandas as pd


def solve(orders):
    a = orders.sort_values("order_id")["amount"]
    rows = []
    for n in [25, 100, len(a)]:
        s = a.head(n)
        rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 1.96 * s.std() / np.sqrt(n)})
    return pd.DataFrame(rows).round(2)
