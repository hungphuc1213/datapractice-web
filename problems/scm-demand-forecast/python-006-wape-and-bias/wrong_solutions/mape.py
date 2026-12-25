# Expected verdict: WA
# Bug: Averages the percentage of each month (MAPE): small months weigh too much
# Bug (vi): Lấy trung bình phần trăm từng tháng (MAPE): tháng bán ít bị tính quá nặng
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
        "wape_pct": ((d["abs_err"] / d["units"].replace(0, np.nan)).groupby(d["sku"]).mean() * 100).round(2),
        "bias_pct": (g["err"] / g["units"] * 100).round(2),
        "naive_wape_pct": (g["abs_naive"] / g["units"] * 100).round(2),
    })
    out["beats_naive"] = np.where(g["abs_err"] < g["abs_naive"], "yes", "no")
    return out.reset_index().sort_values("sku")
