# Expected verdict: WA
# Bug: Uses one standard error: only 68% confidence
# Bug (vi): Chỉ dùng một sai số chuẩn: độ tin cậy 68%
import numpy as np
import pandas as pd


def solve(results):
    p = results.pivot(index="experiment", columns="variant", values=["visitors", "buyers"])
    na, nb = p["visitors"]["A"], p["visitors"]["B"]
    ra, rb = p["buyers"]["A"] / na, p["buyers"]["B"] / nb
    se = np.sqrt(ra * (1 - ra) / na + rb * (1 - rb) / nb)
    d = rb - ra
    out = pd.DataFrame({"diff_points": d * 100, "low": (d - se) * 100, "high": (d + se) * 100})
    out["verdict"] = np.select([out["low"] > 0, out["high"] < 0], ["B better", "B worse"], "Not proven")
    return out.round(2).reset_index().sort_values("experiment")
