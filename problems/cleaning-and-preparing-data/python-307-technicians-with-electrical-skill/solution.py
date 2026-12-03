import numpy as np
import pandas as pd


def solve(technicians):
    import re

    def parse(text):
        if pd.isna(text):
            return []
        parts = [p.strip().lower() for p in re.split(r"[;,]", text)]
        return [p for p in parts if p]

    skills = technicians["skills"].apply(parse)
    out = technicians[["technician_id", "full_name"]].copy()
    out["skill_count"] = skills.str.len()
    return out[skills.apply(lambda s: "electrical" in s)]
