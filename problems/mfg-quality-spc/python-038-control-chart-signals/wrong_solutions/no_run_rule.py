# Expected verdict: WA
# Bug: Looks only for outliers and misses the slow shift
# Bug (vi): Chỉ tìm ngoại lai, bỏ sót sự dịch chuyển từ từ
import numpy as np
import pandas as pd


def solve(samples):
    d = samples.sort_values("sample_no").copy()
    ref = d.loc[d["sample_no"] <= 20, "length_mm"]
    mean, sd = ref.mean(), ref.std(ddof=1)
    d["low"], d["high"] = round(mean - 3 * sd, 3), round(mean + 3 * sd, 3)
    out = (d["length_mm"] - mean).abs() > 3 * sd
    side = np.sign(d["length_mm"] - mean)
    run = side.groupby((side != side.shift()).cumsum()).cumcount() + 1
    d["run_length"] = run
    d["signal"] = np.select([out, run >= 999], ["outside limits", "shift"], "")
    return d[(d["signal"] != "") & (d["sample_no"] > 20)][["sample_no", "length_mm", "low", "high", "run_length", "signal"]]
