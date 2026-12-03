# Expected verdict: WA
# Bug: Uses < instead of ≤, so deliveries exactly on the threshold are left out
# Bug (vi): Dùng < thay vì ≤, nên bỏ sót đơn giao đúng ngưỡng
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame({
        "within_30_pct": g.apply(lambda s: (s < 30).mean() * 100).round(1),
        "within_45_pct": g.apply(lambda s: (s < 45).mean() * 100).round(1),
        "within_60_pct": g.apply(lambda s: (s < 60).mean() * 100).round(1),
    }).reset_index()
    return out.sort_values("city")
