# Expected verdict: WA
# Bug: Expects the same rate for every patient, light or severe
# Bug (vi): Dự kiến cùng một tỷ lệ cho mọi bệnh nhân, nhẹ hay nặng
import numpy as np
import pandas as pd


def solve(results, reference):
    d = results.merge(reference, on="risk_group")
    d["expected"] = d["patients"] * (d["deaths"].sum() / d["patients"].sum())
    out = d.groupby("hospital")[["patients", "deaths", "expected"]].sum()
    ratio = out["deaths"] / out["expected"]
    out["crude_rate_pct"] = (out["deaths"] / out["patients"] * 100).round(2)
    out["oe_ratio"] = ratio.round(2)
    out["reading"] = np.select([out["expected"] < 5, ratio > 1.2, ratio < 0.8], ["Too few cases", "Higher than expected", "Lower than expected"], "As expected")
    out["expected"] = out["expected"].round(2)
    return out.reset_index()[["hospital", "patients", "deaths", "crude_rate_pct", "expected", "oe_ratio", "reading"]].sort_values("hospital")
