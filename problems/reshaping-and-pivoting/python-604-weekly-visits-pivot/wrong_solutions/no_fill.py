# Expected verdict: WA
# Bug: No fillna(0) -> weeks without a class stay NaN
# Bug (vi): Không fillna(0) -> tuần không có lớp vẫn là NaN
import numpy as np
import pandas as pd


def solve(class_attendance):
    weekly = class_attendance.groupby(["week_start", "class_type"], as_index=False)["visits"].sum()
    wide = weekly.pivot(index="week_start", columns="class_type", values="visits")
    wide.columns.name = None
    wide = wide.reset_index()
    wide.insert(0, "week", wide.pop("week_start").dt.strftime("%Y-%m-%d"))
    return wide.sort_values("week")
