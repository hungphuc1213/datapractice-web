# Expected verdict: WA
# Bug: Averages the daily conversion rates -> a quiet day weighs as much as a busy one
# Bug (vi): Lấy trung bình tỷ lệ chuyển đổi các ngày -> ngày vắng nặng ký ngang ngày đông
import numpy as np
import pandas as pd


def solve(daily_traffic):
    df = daily_traffic.assign(rate=daily_traffic["conversions"] / daily_traffic["sessions"])
    g = df.groupby("channel", as_index=False).agg(sessions=("sessions", "sum"), p=("rate", "mean"))
    se = np.sqrt(g["p"] * (1 - g["p"]) / g["sessions"])
    out = pd.DataFrame(
        {
            "channel": g["channel"],
            "sessions": g["sessions"],
            "conversion_rate": g["p"].round(4),
            "ci_low": (g["p"] - 1.96 * se).round(4),
            "ci_high": (g["p"] + 1.96 * se).round(4),
        }
    )
    return out.sort_values("conversion_rate", ascending=False)
