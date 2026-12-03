import numpy as np
import pandas as pd


def solve(ab_daily):
    t = ab_daily.groupby("variant")[["users", "conversions", "refunds"]].sum()
    cr = t["conversions"] / t["users"]
    refund = t["refunds"] / t["conversions"]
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
