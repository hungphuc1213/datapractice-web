# Expected verdict: WA
# Bug: uses the median instead of the mean
# Bug (vi): dùng trung vị thay vì trung bình
import numpy as np


def temp_stats(temps):
    return (int(temps.size), round(float(np.median(temps)), 2), float(temps.min()), float(temps.max()))
