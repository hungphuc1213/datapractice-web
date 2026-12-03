import numpy as np
import pandas as pd


def solve(member_survey):
    d = member_survey["goals"].str.get_dummies(sep="|")
    d.columns = ["goal_" + c.replace(" ", "_") for c in d.columns]
    return pd.concat([member_survey[["member_id"]], d], axis=1)
