# Expected verdict: WA
# Bug: Compares with the whole company: everyone under the strict manager looks weak
# Bug (vi): So với toàn công ty: ai thuộc quản lý nghiêm khắc cũng trông yếu
import numpy as np
import pandas as pd


def solve(ratings):
    d = ratings.copy()
    g = d.groupby("manager")["rating"]
    mean, sd = pd.Series(d["rating"].mean(), index=d.index), pd.Series(d["rating"].std(), index=d.index)
    z = ((d["rating"] - mean) / sd.where(sd > 0)).fillna(0)
    d["manager_avg"] = mean.round(2)
    d["z_score"] = z.round(2)
    d["discuss"] = np.select([z >= 1, z <= -1], ["above team", "below team"], "")
    return d[d["discuss"] != ""].sort_values(["z_score", "employee_id"], ascending=[False, True])[["employee_id", "manager", "rating", "manager_avg", "z_score", "discuss"]]
