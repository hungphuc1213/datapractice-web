# Expected verdict: WA
# Bug: aggfunc='count' -> counts weeks instead of visits
# Bug (vi): aggfunc='count' -> đếm số tuần thay vì lượt tập
import numpy as np
import pandas as pd


def solve(class_attendance, member_survey):
    wide = class_attendance.pivot_table(index="member_id", columns="class_type", values="visits", aggfunc="count", fill_value=0)
    wide.columns.name = None
    classes = list(wide.columns)
    wide["total"] = wide[classes].sum(axis=1)
    wide["favourite"] = wide[classes].idxmax(axis=1)
    scores = member_survey.melt(id_vars="member_id", value_vars=["score_trainers", "score_equipment", "score_cleanliness", "score_value"], value_name="score").groupby("member_id")["score"].mean()
    wide["avg_score"] = wide.index.map(scores).astype(float).round(2)
    return wide.reset_index().sort_values("member_id")
