# Expected verdict: WA
# Bug: Counts skipped questions as 0 in the average
# Bug (vi): Tính câu hỏi bị bỏ qua là 0 trong trung bình
import numpy as np
import pandas as pd


def solve(class_attendance, member_survey):
    wide = class_attendance.pivot_table(index="member_id", columns="class_type", values="visits", aggfunc="sum", fill_value=0)
    wide.columns.name = None
    classes = list(wide.columns)
    wide["total"] = wide[classes].sum(axis=1)
    wide["favourite"] = wide[classes].idxmax(axis=1)
    scores = member_survey.melt(id_vars="member_id", value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], value_name="score").fillna(0).groupby("member_id")["score"].mean()
    wide["avg_score"] = wide.index.map(scores).astype(float).round(2)
    return wide.reset_index().sort_values("member_id")
