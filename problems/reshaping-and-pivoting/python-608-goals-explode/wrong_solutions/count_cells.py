# Expected verdict: WA
# Bug: Counts whole goal strings instead of single goals
# Bug (vi): Đếm nguyên chuỗi mục tiêu thay vì từng mục tiêu
import numpy as np
import pandas as pd


def solve(member_survey):
    out = member_survey["goals"].value_counts().rename_axis("goal").reset_index(name="members")
    return out.sort_values(["members", "goal"], ascending=[False, True])
