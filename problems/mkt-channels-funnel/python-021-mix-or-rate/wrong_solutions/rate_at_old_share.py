# Expected verdict: WA
# Bug: Weights the rate change with the old share, so the parts do not add up
# Bug (vi): Nhân thay đổi tỷ lệ với tỷ trọng cũ nên hai phần không cộng lại đủ
import numpy as np
import pandas as pd


def solve(visits):
    p = visits.pivot(index="device", columns="period", values=["visits", "orders"])
    v0, v1 = p["visits"]["before"], p["visits"]["after"]
    c0, c1 = p["orders"]["before"] / v0, p["orders"]["after"] / v1
    s0, s1 = v0 / v0.sum(), v1 / v1.sum()
    total0 = (s0 * c0).sum()
    out = pd.DataFrame({"cvr_before_pct": c0 * 100, "cvr_after_pct": c1 * 100, "mix_effect": (s1 - s0) * (c0 - total0) * 100, "rate_effect": s0 * (c1 - c0) * 100})
    return out.astype(float).round(3).reset_index().sort_values("device")
