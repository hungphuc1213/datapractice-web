# Expected verdict: WA
# Bug: Multiplies alpha by m instead of dividing
# Bug (vi): Nhân alpha với m thay vì chia
import numpy as np
import pandas as pd


def solve(tests):
    m = len(tests)
    out = tests.copy()
    out["significant_raw"] = np.where(out["p_value"] < 0.05, "yes", "no")
    out["significant_bonferroni"] = np.where(out["p_value"] < min(0.05 * m, 1), "yes", "no")
    return out.sort_values("p_value")
