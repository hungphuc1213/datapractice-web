# Expected verdict: WA
# Bug: Forgets to turn the margin into a fraction (divides by 100 twice)
# Bug (vi): Đổi sai sai số biên sang tỷ lệ (chia 100 hai lần)
import numpy as np
import pandas as pd


import math


def solve(surveys):
    out = surveys.copy()
    e = out["margin_pct"] / 100 * 1.25
    p = out["expected_rate"]
    out["sample_size"] = [math.ceil(1.96 ** 2 * pi * (1 - pi) / ei ** 2) for pi, ei in zip(p, e)]
    out["sample_size_worst_case"] = [math.ceil(1.96 ** 2 * 0.25 / ei ** 2) for ei in e]
    return out.sort_values("survey")
