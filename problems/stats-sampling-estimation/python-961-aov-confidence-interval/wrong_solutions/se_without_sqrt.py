# Expected verdict: WA
# Bug: Divides the sd by n instead of √n -> the interval is far too narrow
# Bug (vi): Chia sd cho n thay vì √n -> khoảng tin cậy hẹp quá mức
import numpy as np
import pandas as pd


def solve(orders):
    a = orders["amount"]
    n, mean, sd = len(a), a.mean(), a.std()
    se = sd / n
    out = pd.DataFrame(
        {"n": [n], "mean": [mean], "sd": [sd], "se": [se], "ci_low": [mean - 1.96 * se], "ci_high": [mean + 1.96 * se]}
    )
    return out.round(2)
