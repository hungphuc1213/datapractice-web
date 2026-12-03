# Expected verdict: WA
# Bug: Keeps skipped questions as NaN rows
# Bug (vi): Giữ câu hỏi bị bỏ qua thành dòng NaN
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars=["member_id", "gym"], value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score")
    long["aspect"] = long["aspect"].str.replace("score_", "", regex=False)
    return long.sort_values(["member_id", "aspect"])
