# Expected verdict: WA
# Bug: No fill_value -> empty cells are NaN instead of 0
# Bug (vi): Không có fill_value -> ô trống là NaN thay vì 0
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum")
    out.columns.name = None
    return out.reset_index()
