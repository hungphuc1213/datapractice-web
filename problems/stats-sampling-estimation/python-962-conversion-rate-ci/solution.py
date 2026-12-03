import numpy as np
import pandas as pd


def solve(daily_traffic):
    g = daily_traffic.groupby("channel", as_index=False)[["sessions", "conversions"]].sum()
    p = g["conversions"] / g["sessions"]
    se = np.sqrt(p * (1 - p) / g["sessions"])
    out = pd.DataFrame(
        {
            "channel": g["channel"],
            "sessions": g["sessions"],
            "conversion_rate": p.round(4),
            "ci_low": (p - 1.96 * se).round(4),
            "ci_high": (p + 1.96 * se).round(4),
        }
    )
    return out.sort_values("conversion_rate", ascending=False)
