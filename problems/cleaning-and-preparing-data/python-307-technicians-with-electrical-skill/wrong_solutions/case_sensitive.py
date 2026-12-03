# Expected verdict: WA
# Bug: Does not lower-case -> 'Electrical' and 'ELECTRICAL' are missed
# Bug (vi): Không viết thường -> sót 'Electrical' và 'ELECTRICAL'
import numpy as np
import pandas as pd


def solve(technicians):
    import re
    skills = technicians["skills"].apply(lambda t: [] if pd.isna(t) else [p.strip() for p in re.split(r"[;,]", t) if p.strip()])
    out = technicians[["technician_id", "full_name"]].copy()
    out["skill_count"] = skills.str.len()
    return out[skills.apply(lambda s: "electrical" in s)]
