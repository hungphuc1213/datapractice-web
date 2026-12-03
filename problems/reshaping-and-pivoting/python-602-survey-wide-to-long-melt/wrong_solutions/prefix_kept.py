# Expected verdict: WA
# Bug: Keeps the 'score_' prefix in aspect
# Bug (vi): Giữ tiền tố 'score_' trong aspect
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars=["member_id", "gym"], value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score").dropna(subset=["score"])
    return long.sort_values(["member_id", "aspect"])
