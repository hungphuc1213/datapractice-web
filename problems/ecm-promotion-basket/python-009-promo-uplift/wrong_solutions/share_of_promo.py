# Expected verdict: WA
# Bug: Divides by the promotion units
# Bug (vi): Chia cho số bán khi khuyến mãi
import numpy as np
import pandas as pd


def solve(daily_sales):
    d = daily_sales.copy()
    d["dow"] = d["sale_date"].dt.dayofweek
    base = d[d["promo"] == "no"].groupby(["store", "dow"])["units"].mean().rename("base").reset_index()
    p = d[d["promo"] == "yes"].merge(base, on=["store", "dow"])
    g = p.groupby("store").agg(promo_units=("units", "sum"), baseline_units=("base", "sum"))
    g["incremental_units"] = g["promo_units"] - g["baseline_units"]
    g["uplift_pct"] = (g["incremental_units"] / g["promo_units"] * 100).round(2)
    g[["baseline_units", "incremental_units"]] = g[["baseline_units", "incremental_units"]].round(1)
    return g.reset_index().sort_values("store")
