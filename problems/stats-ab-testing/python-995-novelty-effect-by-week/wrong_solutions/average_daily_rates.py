# Expected verdict: WA
# Bug: Averages the daily rates instead of pooling users and conversions
# Bug (vi): Lấy trung bình tỷ lệ từng ngày thay vì gộp users và conversions
import numpy as np
import pandas as pd


def solve(daily):
    d = daily.assign(cr=daily["conversions"] / daily["users"])
    cr = d.groupby(["week", "variant"])["cr"].mean().unstack("variant")
    out = pd.DataFrame({
        "week": cr.index,
        "cr_a_pct": (cr["A"] * 100).round(3).values,
        "cr_b_pct": (cr["B"] * 100).round(3).values,
        "uplift_pct": ((cr["B"] / cr["A"] - 1) * 100).round(1).values,
    })
    return out.sort_values("week")
