# Expected verdict: WA
# Bug: Counts visits, so two patients with three visits each look like six
# Bug (vi): Đếm lượt khám nên hai bệnh nhân khám ba lần trông như sáu người
import numpy as np
import pandas as pd


def solve(visits):
    n = visits.groupby(["district", "diagnosis"])["patient_id"].count().reset_index(name="n")
    n["shown"] = np.where(n["n"] < 5, "<5", n["n"].astype(str))
    small = (n["n"] < 5).groupby(n["district"]).sum()
    for district in small[small == 1].index:
        rest = n[(n["district"] == district) & (n["n"] >= 5)].sort_values(["n", "diagnosis"])
        if len(rest):
            n.loc[rest.index[0], "shown"] = "hidden"
    n["district_total"] = n.groupby("district")["n"].transform("sum")
    return n[["district", "diagnosis", "shown", "district_total"]].sort_values(["district", "diagnosis"])
