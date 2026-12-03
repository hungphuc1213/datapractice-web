# Expected verdict: WA
# Bug: Uses the number of days as n in the standard error instead of the number of sessions
# Bug (vi): Dùng số ngày làm n trong sai số chuẩn thay vì số phiên
import numpy as np
import pandas as pd


def solve(daily_traffic):
    g = daily_traffic.groupby("channel", as_index=False).agg(
        sessions=("sessions", "sum"), conversions=("conversions", "sum"), days=("day", "count")
    )
    p = g["conversions"] / g["sessions"]
    se = np.sqrt(p * (1 - p) / g["days"])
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
