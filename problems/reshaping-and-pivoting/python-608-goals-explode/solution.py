import numpy as np
import pandas as pd


def solve(member_survey):
    g = member_survey[["member_id", "goals"]].dropna()
    g = g.assign(goal=g["goals"].str.split("|")).explode("goal").drop_duplicates(["member_id", "goal"])
    out = g["goal"].value_counts().rename_axis("goal").reset_index(name="members")
    return out.sort_values(["members", "goal"], ascending=[False, True])
