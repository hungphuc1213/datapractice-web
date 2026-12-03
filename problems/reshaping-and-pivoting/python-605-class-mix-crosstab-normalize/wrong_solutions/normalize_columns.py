# Expected verdict: WA
# Bug: normalize='columns' -> share of each class's visits by gym (columns sum to 100)
# Bug (vi): normalize='columns' -> tỉ trọng lượt của mỗi lớp theo chi nhánh (cột cộng lại 100)
import numpy as np
import pandas as pd


def solve(class_attendance):
    ct = pd.crosstab(class_attendance["gym"], class_attendance["class_type"], values=class_attendance["visits"], aggfunc="sum", normalize="columns").fillna(0)
    ct = (ct * 100).round(1)
    ct.columns.name = None
    return ct.reset_index().sort_values("gym")
