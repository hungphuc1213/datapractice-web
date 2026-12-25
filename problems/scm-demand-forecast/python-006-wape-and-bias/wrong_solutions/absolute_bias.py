# Expected verdict: WA
# Bug: Uses absolute errors for the bias, which hides its direction
# Bug (vi): Dùng sai số tuyệt đối cho bias nên mất chiều lệch
import numpy as np
import pandas as pd


def solve(forecasts, actuals):
    d = forecasts.merge(actuals, on=["sku", "month"], how="left")
    d["units"] = d["units"].fillna(0)
    d["err"] = d["forecast"] - d["units"]
    d["abs_err"] = d["err"].abs()
    d["abs_naive"] = (d["naive_forecast"] - d["units"]).abs()
    g = d.groupby("sku")[["units", "err", "abs_err", "abs_naive"]].sum()
    out = pd.DataFrame({
        "wape_pct": (g["abs_err"] / g["units"] * 100).round(2),
        "bias_pct": (g["abs_err"] / g["units"] * 100).round(2),
        "naive_wape_pct": (g["abs_naive"] / g["units"] * 100).round(2),
    })
    out["beats_naive"] = np.where(g["abs_err"] < g["abs_naive"], "yes", "no")
    return out.reset_index().sort_values("sku")
