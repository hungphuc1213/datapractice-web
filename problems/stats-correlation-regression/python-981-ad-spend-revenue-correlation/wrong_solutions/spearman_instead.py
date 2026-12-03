# Expected verdict: WA
# Bug: Uses the Spearman rank correlation instead of Pearson
# Bug (vi): Dùng tương quan hạng Spearman thay vì Pearson
import numpy as np
import pandas as pd


def solve(weekly_marketing):
    rows = []
    for channel, g in weekly_marketing.groupby("channel"):
        r = g["ad_spend"].rank().corr(g["revenue"].rank())
        rows.append({"channel": channel, "weeks": len(g), "pearson_r": round(r, 4), "r_squared": round(r**2, 4)})
    return pd.DataFrame(rows).sort_values("pearson_r", ascending=False)
