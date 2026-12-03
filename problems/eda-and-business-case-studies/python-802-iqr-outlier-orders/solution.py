import numpy as np
import pandas as pd


def solve(orders):
    q1, q3 = orders["amount_usd"].quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    out = orders[(orders["amount_usd"] < low) | (orders["amount_usd"] > high)].copy()
    out["side"] = np.where(out["amount_usd"] > high, "high", "low")
    return out.sort_values("amount_usd", ascending=False)[["order_id", "customer_id", "amount_usd", "side"]]
