# Expected verdict: WA
# Bug: Lists only the weak ones and forgets the strong employees of the strict manager
# Bug (vi): Chỉ liệt kê người yếu, quên người giỏi của quản lý nghiêm khắc
import numpy as np
import pandas as pd


def solve(ratings):
    d = ratings.copy()
    g = d.groupby("manager")["rating"]
    mean, sd = g.transform("mean"), g.transform(lambda s: s.std(ddof=1))
    z = ((d["rating"] - mean) / sd.where(sd > 0)).fillna(0)
    d["manager_avg"] = mean.round(2)
    d["z_score"] = z.round(2)
    d["discuss"] = np.select([z >= 1, z <= -1], ["above team", "below team"], "")
    return d[d["discuss"] == "below team"].sort_values(["z_score", "employee_id"], ascending=[False, True])[["employee_id", "manager", "rating", "manager_avg", "z_score", "discuss"]]
