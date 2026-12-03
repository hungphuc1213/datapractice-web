# Expected verdict: WA
# Bug: Returns counts instead of percentages
# Bug (vi): Trả về số lượng thay vì phần trăm
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame({
        "within_30_pct": g.apply(lambda s: (s <= 30).sum() * 1.0).round(1),
        "within_45_pct": g.apply(lambda s: (s <= 45).sum() * 1.0).round(1),
        "within_60_pct": g.apply(lambda s: (s <= 60).sum() * 1.0).round(1),
    }).reset_index()
    return out.sort_values("city")
