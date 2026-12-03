# Expected verdict: WA
# Bug: Averages daily conversion and refund rates instead of dividing the totals
# Bug (vi): Lấy trung bình tỷ lệ chuyển đổi và hoàn tiền theo ngày thay vì chia trên tổng
import numpy as np
import pandas as pd


def solve(ab_daily):
    d = ab_daily.assign(
        cr=ab_daily["conversions"] / ab_daily["users"], refund=ab_daily["refunds"] / ab_daily["conversions"]
    )
    m = d.groupby("variant")[["cr", "refund"]].mean()
    t = ab_daily.groupby("variant")[["users", "conversions"]].sum()
    cr, refund = m["cr"], m["refund"]
    pooled = t["conversions"].sum() / t["users"].sum()
    z = (cr["B"] - cr["A"]) / np.sqrt(pooled * (1 - pooled) * (1 / t.loc["A", "users"] + 1 / t.loc["B", "users"]))
    ok = z > 1.96 and refund["B"] <= 1.10 * refund["A"]
    return pd.DataFrame(
        {
            "cr_a": [round(cr["A"], 4)],
            "cr_b": [round(cr["B"], 4)],
            "z_stat": [round(z, 3)],
            "refund_rate_a": [round(refund["A"], 4)],
            "refund_rate_b": [round(refund["B"], 4)],
            "decision": ["rollout" if ok else "hold"],
        }
    )
