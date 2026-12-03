# Expected verdict: WA
# Bug: Reports E[X²] as the variance (forgets to subtract E[X]²)
# Bug (vi): Báo cáo E[X²] làm phương sai (quên trừ E[X]²)
import numpy as np
import pandas as pd


def solve(order_dist):
    d = order_dist.assign(x_p=order_dist["orders"] * order_dist["prob"],
                          x2_p=order_dist["orders"] ** 2 * order_dist["prob"])
    g = d.groupby("store")
    out = pd.DataFrame({"expected_orders": g["x_p"].sum()})
    out["variance"] = g["x2_p"].sum()
    out["sd"] = np.sqrt(out["variance"])
    return out.round(3).reset_index().sort_values("store")
