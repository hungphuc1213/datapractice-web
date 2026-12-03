# Expected verdict: WA
# Bug: Computes the percentiles on all orders and repeats them for every city
# Bug (vi): Tính percentile trên toàn bộ đơn rồi lặp lại cho mọi thành phố
import numpy as np
import pandas as pd


def solve(deliveries):
    m = deliveries["minutes"]
    out = deliveries.groupby("city", as_index=False).size().rename(columns={"size": "orders"})
    out["p50"] = round(m.quantile(0.5), 1)
    out["p90"] = round(m.quantile(0.9), 1)
    out["p99"] = round(m.quantile(0.99), 1)
    return out.sort_values("city")
