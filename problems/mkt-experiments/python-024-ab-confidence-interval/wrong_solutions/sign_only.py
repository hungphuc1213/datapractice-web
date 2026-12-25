# Expected verdict: WA
# Bug: Names a winner from the sign of the difference
# Bug (vi): Tuyên bố người thắng chỉ dựa vào dấu của chênh lệch
import numpy as np
import pandas as pd


def solve(results):
    p = results.pivot(index="experiment", columns="variant", values=["visitors", "buyers"])
    na, nb = p["visitors"]["A"], p["visitors"]["B"]
    ra, rb = p["buyers"]["A"] / na, p["buyers"]["B"] / nb
    se = np.sqrt(ra * (1 - ra) / na + rb * (1 - rb) / nb)
    d = rb - ra
    out = pd.DataFrame({"diff_points": d * 100, "low": (d - 1.96 * se) * 100, "high": (d + 1.96 * se) * 100})
    out["verdict"] = np.select([out["diff_points"] > 0, out["diff_points"] < 0], ["B better", "B worse"], "Not proven")
    return out.round(2).reset_index().sort_values("experiment")
