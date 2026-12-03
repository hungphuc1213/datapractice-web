# Expected verdict: WA
# Bug: uses × 5 / 9 (the inverse conversion)
# Bug (vi): dùng × 5 / 9 (phép đổi ngược)
import numpy as np


def to_fahrenheit(temps):
    return np.round(temps * 5 / 9 + 32, 1).tolist()
