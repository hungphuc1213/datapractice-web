# Expected verdict: WA
# Bug: Multiplies the mix with the plain CVR: every growing device looks like a gain
# Bug (vi): Nhân cơ cấu với CVR thường: thiết bị nào tăng cũng trông như có lợi
import numpy as np
import pandas as pd


def solve(visits):
    p = visits.pivot(index="device", columns="period", values=["visits", "orders"])
    v0, v1 = p["visits"]["before"], p["visits"]["after"]
    c0, c1 = p["orders"]["before"] / v0, p["orders"]["after"] / v1
    s0, s1 = v0 / v0.sum(), v1 / v1.sum()
    total0 = (s0 * c0).sum()
    out = pd.DataFrame({"cvr_before_pct": c0 * 100, "cvr_after_pct": c1 * 100, "mix_effect": (s1 - s0) * c0 * 100, "rate_effect": s1 * (c1 - c0) * 100})
    return out.astype(float).round(3).reset_index().sort_values("device")
