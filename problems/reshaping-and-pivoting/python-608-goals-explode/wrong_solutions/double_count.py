# Expected verdict: WA
# Bug: No de-duplication -> a goal ticked twice counts twice
# Bug (vi): Không bỏ trùng -> mục tiêu chọn hai lần bị tính hai lần
import numpy as np
import pandas as pd


def solve(member_survey):
    g = member_survey[["member_id", "goals"]].dropna()
    g = g.assign(goal=g["goals"].str.split("|")).explode("goal")
    out = g["goal"].value_counts().rename_axis("goal").reset_index(name="members")
    return out.sort_values(["members", "goal"], ascending=[False, True])
