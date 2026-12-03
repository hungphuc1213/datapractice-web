# Expected verdict: WA
# Bug: Uses `interpolation='lower'` (nearest rank below) instead of the default linear interpolation
# Bug (vi): Dùng `interpolation='lower'` (lấy hạng gần nhất bên dưới) thay vì nội suy tuyến tính mặc định
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame(
        {
            "orders": g.size(),
            "p50": g.quantile(0.5, interpolation="lower"),
            "p90": g.quantile(0.9, interpolation="lower"),
            "p99": g.quantile(0.99, interpolation="lower"),
        }
    ).reset_index()
    out[["p50", "p90", "p99"]] = out[["p50", "p90", "p99"]].round(1)
    return out.sort_values("city")
