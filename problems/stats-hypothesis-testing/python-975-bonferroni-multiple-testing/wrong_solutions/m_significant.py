# Expected verdict: WA
# Bug: Divides by the number of raw-significant tests instead of all tests
# Bug (vi): Chia cho số kiểm định có ý nghĩa thô thay vì tổng số kiểm định
import numpy as np
import pandas as pd


def solve(tests):
    m = len(tests)
    out = tests.copy()
    out["significant_raw"] = np.where(out["p_value"] < 0.05, "yes", "no")
    out["significant_bonferroni"] = np.where(out["p_value"] < 0.05 / max((out["p_value"] < 0.05).sum(), 1), "yes", "no")
    return out.sort_values("p_value")
