# Expected verdict: WA
# Bug: Adds only the Total column, no Total row
# Bug (vi): Chỉ thêm cột Total, không có dòng Total
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum", fill_value=0)
    out["Total"] = out.sum(axis=1)
    out.columns.name = None
    return out.reset_index()
