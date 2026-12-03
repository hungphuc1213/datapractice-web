# Expected verdict: WA
# Bug: No values/aggfunc -> shares of rows, not of visits
# Bug (vi): Không có values/aggfunc -> tỉ trọng theo số dòng, không theo lượt tập
import numpy as np
import pandas as pd


def solve(class_attendance):
    ct = pd.crosstab(class_attendance["gym"], class_attendance["class_type"], normalize="index")
    ct = (ct * 100).round(1)
    ct.columns.name = None
    return ct.reset_index().sort_values("gym")
