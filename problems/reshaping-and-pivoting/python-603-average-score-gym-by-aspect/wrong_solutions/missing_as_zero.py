# Expected verdict: WA
# Bug: Fills skipped answers with 0 -> drags cleanliness down
# Bug (vi): Điền 0 cho câu bị bỏ qua -> kéo điểm vệ sinh xuống
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars="gym", value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score").fillna(0)
    long["aspect"] = long["aspect"].str.replace("score_", "", regex=False)
    out = long.pivot_table(index="gym", columns="aspect", values="score", aggfunc="mean").round(2)
    out.columns.name = None
    return out.reset_index().sort_values("gym")
