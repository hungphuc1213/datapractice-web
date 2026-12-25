# Expected verdict: WA
# Bug: Leaves the promotion days in the baseline
# Bug (vi): Để ngày khuyến mãi lẫn trong baseline
import numpy as np
import pandas as pd


def solve(daily_sales):
    d = daily_sales.copy()
    d["dow"] = d["sale_date"].dt.dayofweek
    base = d.groupby(["store", "dow"])["units"].mean().rename("base").reset_index()
    p = d[d["promo"] == "yes"].merge(base, on=["store", "dow"])
    g = p.groupby("store").agg(promo_units=("units", "sum"), baseline_units=("base", "sum"))
    g["incremental_units"] = g["promo_units"] - g["baseline_units"]
    g["uplift_pct"] = (g["incremental_units"] / g["baseline_units"] * 100).round(2)
    g[["baseline_units", "incremental_units"]] = g[["baseline_units", "incremental_units"]].round(1)
    return g.reset_index().sort_values("store")
