# Expected verdict: WA
# Bug: Counts members instead of summing visits
# Bug (vi): Đếm hội viên thay vì cộng lượt tập
import numpy as np
import pandas as pd


def solve(class_attendance):
    weekly = class_attendance.groupby(["week_start", "class_type"], as_index=False)["visits"].count()
    wide = weekly.pivot(index="week_start", columns="class_type", values="visits").fillna(0).astype(int)
    wide.columns.name = None
    wide = wide.reset_index()
    wide.insert(0, "week", wide.pop("week_start").dt.strftime("%Y-%m-%d"))
    return wide.sort_values("week")
