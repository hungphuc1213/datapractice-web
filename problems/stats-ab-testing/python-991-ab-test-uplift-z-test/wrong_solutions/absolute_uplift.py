# Expected verdict: WA
# Bug: Reports the difference in percentage points (cr_b − cr_a) × 100 as the uplift
# Bug (vi): Báo cáo chênh lệch điểm phần trăm (cr_b − cr_a) × 100 làm uplift
import numpy as np
import pandas as pd


def solve(ab_users):
    g = ab_users.groupby("variant")["converted"].agg(["count", "sum"])
    na, nb = g.loc["A", "count"], g.loc["B", "count"]
    pa, pb = g.loc["A", "sum"] / na, g.loc["B", "sum"] / nb
    pooled = (g.loc["A", "sum"] + g.loc["B", "sum"]) / (na + nb)
    z = (pb - pa) / np.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    return pd.DataFrame(
        {
            "users_a": [int(na)],
            "users_b": [int(nb)],
            "cr_a": [round(pa, 4)],
            "cr_b": [round(pb, 4)],
            "uplift_pct": [round((pb - pa) * 100, 2)],
            "z_stat": [round(z, 3)],
            "significant": ["yes" if abs(z) > 1.96 else "no"],
        }
    )
