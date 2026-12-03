# Expected verdict: WA
# Bug: Uses the unpooled standard error √(p_A(1−p_A)/n_A + p_B(1−p_B)/n_B) instead of the pooled one
# Bug (vi): Dùng sai số chuẩn không gộp √(p_A(1−p_A)/n_A + p_B(1−p_B)/n_B) thay vì sai số chuẩn gộp
import numpy as np
import pandas as pd


def solve(ab_users):
    g = ab_users.groupby("variant")["converted"].agg(["count", "sum"])
    na, nb = g.loc["A", "count"], g.loc["B", "count"]
    pa, pb = g.loc["A", "sum"] / na, g.loc["B", "sum"] / nb
    pooled = (g.loc["A", "sum"] + g.loc["B", "sum"]) / (na + nb)
    z = (pb - pa) / np.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    return pd.DataFrame(
        {
            "users_a": [int(na)],
            "users_b": [int(nb)],
            "cr_a": [round(pa, 4)],
            "cr_b": [round(pb, 4)],
            "uplift_pct": [round((pb / pa - 1) * 100, 2)],
            "z_stat": [round(z, 3)],
            "significant": ["yes" if abs(z) > 1.96 else "no"],
        }
    )
