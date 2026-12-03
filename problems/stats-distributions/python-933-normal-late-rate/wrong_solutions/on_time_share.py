# Expected verdict: WA
# Bug: Returns P(X < promise), the on-time share, instead of the late share
# Bug (vi): Trả về P(X < cam kết), tức tỷ lệ đúng hạn, thay vì tỷ lệ trễ
import numpy as np
import pandas as pd


import math


def solve(deliveries, sla):
    rows = []
    for _, r in sla.iterrows():
        s = deliveries.loc[deliveries["zone"] == r["zone"], "minutes"]
        mean, sd = s.mean(), s.std(ddof=1)
        z = (r["promise_min"] - mean) / sd
        rows.append({"zone": r["zone"], "mean_min": round(mean, 2), "sd_min": round(sd, 2), "z": round(z, 2),
                     "est_late_pct": round(100 - 50 * math.erfc(z / math.sqrt(2)), 2),
                     "actual_late_pct": round((s > r["promise_min"]).mean() * 100, 2)})
    return pd.DataFrame(rows).sort_values("zone")
