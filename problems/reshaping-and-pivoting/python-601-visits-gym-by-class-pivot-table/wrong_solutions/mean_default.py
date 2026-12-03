# Expected verdict: WA
# Bug: Default aggfunc is mean -> average visits per row, not totals
# Bug (vi): aggfunc mặc định là mean -> ra lượt trung bình mỗi dòng, không phải tổng
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", fill_value=0)
    out.columns.name = None
    return out.reset_index()
