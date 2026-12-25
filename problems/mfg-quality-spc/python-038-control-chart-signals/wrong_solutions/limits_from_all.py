# Expected verdict: WA
# Bug: Calculates the limits with the bad samples, so they widen and hide the problem
# Bug (vi): Tính giới hạn gồm cả mẫu xấu nên giới hạn giãn ra và che mất vấn đề
import numpy as np
import pandas as pd


def solve(samples):
    d = samples.sort_values("sample_no").copy()
    ref = d["length_mm"]
    mean, sd = ref.mean(), ref.std(ddof=1)
    d["low"], d["high"] = round(mean - 3 * sd, 3), round(mean + 3 * sd, 3)
    out = (d["length_mm"] - mean).abs() > 3 * sd
    side = np.sign(d["length_mm"] - mean)
    run = side.groupby((side != side.shift()).cumsum()).cumcount() + 1
    d["run_length"] = run
    d["signal"] = np.select([out, (run >= 8) & (side != 0)], ["outside limits", "shift"], "")
    return d[(d["signal"] != "") & (d["sample_no"] > 20)][["sample_no", "length_mm", "low", "high", "run_length", "signal"]]
