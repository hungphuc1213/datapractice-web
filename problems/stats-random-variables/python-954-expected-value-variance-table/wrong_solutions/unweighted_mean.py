# Expected verdict: WA
# Bug: Averages the k values without weighting them by their probability
# Bug (vi): Lấy trung bình các giá trị k mà không nhân trọng số xác suất
import numpy as np
import pandas as pd


def solve(order_dist):
    d = order_dist.assign(x_p=order_dist["orders"] * order_dist["prob"],
                          x2_p=order_dist["orders"] ** 2 * order_dist["prob"])
    g = d.groupby("store")
    out = pd.DataFrame({"expected_orders": g["orders"].mean()})
    out["variance"] = g["x2_p"].sum() - out["expected_orders"] ** 2
    out["sd"] = np.sqrt(out["variance"])
    return out.round(3).reset_index().sort_values("store")
