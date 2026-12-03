# Expected verdict: WA
# Bug: replaces NaN with 0 before averaging (pulls the mean down)
# Bug (vi): thay NaN bằng 0 trước khi tính trung bình (kéo trung bình xuống)
import numpy as np


def nan_summary(temps):
    filled = np.nan_to_num(temps, nan=0.0)
    return {"missing": int(np.isnan(temps).sum()), "mean": round(float(filled.mean()), 2), "max": float(filled.max())}
