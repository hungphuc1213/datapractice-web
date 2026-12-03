# Expected verdict: WA
# Bug: Rounds to the nearest integer instead of up
# Bug (vi): Làm tròn đến số nguyên gần nhất thay vì làm tròn lên
import numpy as np
import pandas as pd


import math


def solve(surveys):
    out = surveys.copy()
    e = out["margin_pct"] / 100
    p = out["expected_rate"]
    out["sample_size"] = [round(1.96 ** 2 * pi * (1 - pi) / ei ** 2) for pi, ei in zip(p, e)]
    out["sample_size_worst_case"] = [math.ceil(1.96 ** 2 * 0.25 / ei ** 2) for ei in e]
    return out.sort_values("survey")
