# Expected verdict: WA
# Bug: Counts empty pieces -> a trailing ';' adds a skill
# Bug (vi): Đếm cả mảnh rỗng -> dấu ';' ở cuối làm tăng số kỹ năng
import numpy as np
import pandas as pd


def solve(technicians):
    import re
    skills = technicians["skills"].fillna("").apply(lambda t: [p.strip().lower() for p in re.split(r"[;,]", t)])
    out = technicians[["technician_id", "full_name"]].copy()
    out["skill_count"] = skills.str.len()
    return out[skills.apply(lambda s: "electrical" in s)]
