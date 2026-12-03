# Expected verdict: WA
# Bug: Forgets the goal_ prefix and the underscores
# Bug (vi): Quên tiền tố goal_ và dấu gạch dưới
import numpy as np
import pandas as pd


def solve(member_survey):
    d = member_survey["goals"].str.get_dummies(sep="|")
    return pd.concat([member_survey[["member_id"]], d], axis=1)
