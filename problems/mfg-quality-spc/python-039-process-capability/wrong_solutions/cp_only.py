# Expected verdict: WA
# Bug: Decides with Cp and ignores that the process is not centred
# Bug (vi): Kết luận bằng Cp, bỏ qua việc quy trình bị lệch tâm
import numpy as np
import pandas as pd


def solve(measurements, spec):
    lo, hi = spec["lower_spec"].iloc[0], spec["upper_spec"].iloc[0]
    g = measurements.groupby("machine")["diameter_mm"].agg(["mean", "std"])
    cp = (hi - lo) / (6 * g["std"])
    cpk = np.minimum(hi - g["mean"], g["mean"] - lo) / (3 * g["std"])
    g["cp"], g["cpk"] = cp.round(2), cpk.round(2)
    g["advice"] = np.select([cp >= 1.33, cpk >= 1.33], ["Capable", "Centre the process"], "Reduce the variation")
    g["mean"], g["std"] = g["mean"].round(3), g["std"].round(3)
    return g.reset_index().sort_values("machine")[["machine", "mean", "std", "cp", "cpk", "advice"]]
