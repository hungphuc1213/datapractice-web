# Expected verdict: WA
# Bug: aggfunc='count' -> counts weekly rows instead of summing visits
# Bug (vi): aggfunc='count' -> đếm số dòng tuần thay vì cộng lượt tập
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="count", fill_value=0)
    out.columns.name = None
    return out.reset_index()
