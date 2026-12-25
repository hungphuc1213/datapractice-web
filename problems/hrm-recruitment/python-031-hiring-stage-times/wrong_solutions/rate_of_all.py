# Expected verdict: WA
# Bug: Divides by all applications, so late steps look terrible
# Bug (vi): Chia cho toàn bộ hồ sơ nên bước sau trông rất tệ
import numpy as np
import pandas as pd


def solve(stage_log):
    order = ["Applied", "Screened", "Interviewed", "Offered", "Accepted"]
    w = stage_log.pivot(index="application_id", columns="stage", values="reached_on").reindex(columns=order)
    rows = []
    for a, b in zip(order, order[1:]):
        days = (w[b] - w[a]).dt.days.dropna()
        rows.append((f"{a} → {b}", len(days), round(len(days) / len(w) * 100, 1), float(days.median()), int((days > 14).sum())))
    return pd.DataFrame(rows, columns=["step", "candidates", "pass_rate_pct", "median_days", "over_14_days"])
