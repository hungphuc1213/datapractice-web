# Expected verdict: WA
# Bug: Default margins_name 'All' instead of 'Total'
# Bug (vi): Tên mặc định 'All' thay vì 'Total'
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum", fill_value=0, margins=True).astype(int)
    out.columns.name = None
    return out.reset_index()
