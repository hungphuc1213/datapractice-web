# Expected verdict: WA
# Bug: pd.get_dummies on the whole text -> one column per combination of goals
# Bug (vi): pd.get_dummies trên nguyên chuỗi -> mỗi tổ hợp mục tiêu một cột
import numpy as np
import pandas as pd


def solve(member_survey):
    d = pd.get_dummies(member_survey["goals"], prefix="goal", dtype=int)
    d.columns = [c.replace(" ", "_") for c in d.columns]
    return pd.concat([member_survey[["member_id"]], d], axis=1)
