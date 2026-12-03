import numpy as np
import pandas as pd


def solve(daily):
    g = daily.groupby(["week", "variant"])[["users", "conversions"]].sum()
    cr = (g["conversions"] / g["users"]).unstack("variant")
    out = pd.DataFrame({
        "week": cr.index,
        "cr_a_pct": (cr["A"] * 100).round(3).values,
        "cr_b_pct": (cr["B"] * 100).round(3).values,
        "uplift_pct": ((cr["B"] / cr["A"] - 1) * 100).round(1).values,
    })
    return out.sort_values("week")
