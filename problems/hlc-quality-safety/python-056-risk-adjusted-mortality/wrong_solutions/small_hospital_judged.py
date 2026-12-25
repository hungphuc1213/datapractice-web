# Expected verdict: WA
# Bug: Judges a hospital with one or two expected cases
# Bug (vi): Đánh giá cả bệnh viện chỉ có một hai ca dự kiến
import numpy as np
import pandas as pd


def solve(results, reference):
    d = results.merge(reference, on="risk_group")
    d["expected"] = d["patients"] * d["expected_rate"]
    out = d.groupby("hospital")[["patients", "deaths", "expected"]].sum()
    ratio = out["deaths"] / out["expected"]
    out["crude_rate_pct"] = (out["deaths"] / out["patients"] * 100).round(2)
    out["oe_ratio"] = ratio.round(2)
    out["reading"] = np.select([out["expected"] < 0, ratio > 1.2, ratio < 0.8], ["Too few cases", "Higher than expected", "Lower than expected"], "As expected")
    out["expected"] = out["expected"].round(2)
    return out.reset_index()[["hospital", "patients", "deaths", "crude_rate_pct", "expected", "oe_ratio", "reading"]].sort_values("hospital")
