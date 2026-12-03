import numpy as np
import pandas as pd


def solve(experiments):
    out = experiments.copy()
    e = (out["users_a"] + out["users_b"]) / 2
    chi2 = (out["users_a"] - e) ** 2 / e + (out["users_b"] - e) ** 2 / e
    out["share_a_pct"] = (out["users_a"] / (out["users_a"] + out["users_b"]) * 100).round(2)
    out["chi2"] = chi2.round(3)
    out["srm"] = np.where(chi2 > 3.841, "yes", "no")
    return out.sort_values("experiment")
