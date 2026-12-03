import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame(
        {
            "orders": g.size(),
            "p50": g.quantile(0.5),
            "p90": g.quantile(0.9),
            "p99": g.quantile(0.99),
        }
    ).reset_index()
    out[["p50", "p90", "p99"]] = out[["p50", "p90", "p99"]].round(1)
    return out.sort_values("city")
