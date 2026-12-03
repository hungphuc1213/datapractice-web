# Expected verdict: WA
# Bug: Uses mean ± 1.5 std instead of the IQR fences
# Bug (vi): Dùng trung bình ± 1.5 std thay vì hàng rào IQR
import numpy as np
import pandas as pd


def solve(orders):
    m, s = orders["amount_usd"].mean(), orders["amount_usd"].std()
    out = orders[(orders["amount_usd"] - m).abs() > 1.5 * s].copy()
    out["side"] = np.where(out["amount_usd"] > m, "high", "low")
    return out.sort_values("amount_usd", ascending=False)[["order_id", "customer_id", "amount_usd", "side"]]
