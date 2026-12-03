# Expected verdict: WA
# Bug: Decides from the z-test alone -> rolls out a variant that makes refunds much worse
# Bug (vi): Quyết định chỉ dựa vào z-test -> rollout một biến thể làm tỷ lệ hoàn tiền tệ hơn nhiều
import numpy as np
import pandas as pd


def solve(ab_daily):
    t = ab_daily.groupby("variant")[["users", "conversions", "refunds"]].sum()
    cr = t["conversions"] / t["users"]
    refund = t["refunds"] / t["conversions"]
    pooled = t["conversions"].sum() / t["users"].sum()
    z = (cr["B"] - cr["A"]) / np.sqrt(pooled * (1 - pooled) * (1 / t.loc["A", "users"] + 1 / t.loc["B", "users"]))
    return pd.DataFrame(
        {
            "cr_a": [round(cr["A"], 4)],
            "cr_b": [round(cr["B"], 4)],
            "z_stat": [round(z, 3)],
            "refund_rate_a": [round(refund["A"], 4)],
            "refund_rate_b": [round(refund["B"], 4)],
            "decision": ["rollout" if z > 1.96 else "hold"],
        }
    )
