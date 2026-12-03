# Expected verdict: WA
# Bug: Reports the latest week instead of the week with the most visits
# Bug (vi): Báo cáo tuần gần nhất thay vì tuần có nhiều lượt nhất
import numpy as np
import pandas as pd


def solve(class_attendance):
    s = class_attendance.groupby(["class_type", "week_start"])["visits"].sum()
    wide = s.unstack("week_start", fill_value=0)
    out = pd.DataFrame({"best_week": wide.columns.max().strftime("%Y-%m-%d"), "best_visits": wide.max(axis=1), "weeks_active": (wide > 0).sum(axis=1)})
    return out.reset_index().sort_values("class_type")
