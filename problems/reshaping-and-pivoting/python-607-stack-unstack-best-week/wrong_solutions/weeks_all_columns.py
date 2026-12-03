# Expected verdict: WA
# Bug: weeks_active = number of columns -> counts weeks with 0 visits too
# Bug (vi): weeks_active = số cột -> đếm cả tuần không có lượt
import numpy as np
import pandas as pd


def solve(class_attendance):
    s = class_attendance.groupby(["class_type", "week_start"])["visits"].sum()
    wide = s.unstack("week_start", fill_value=0)
    out = pd.DataFrame({"best_week": wide.idxmax(axis=1).dt.strftime("%Y-%m-%d"), "best_visits": wide.max(axis=1), "weeks_active": wide.shape[1]})
    return out.reset_index().sort_values("class_type")
