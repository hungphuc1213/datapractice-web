# Expected verdict: WA
# Bug: Uses the median instead of the mean
# Bug (vi): Dùng trung vị thay vì trung bình
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars="gym", value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score")
    long["aspect"] = long["aspect"].str.replace("score_", "", regex=False)
    out = long.pivot_table(index="gym", columns="aspect", values="score", aggfunc="median").round(2)
    out.columns.name = None
    return out.reset_index().sort_values("gym")
