# Expected verdict: WA
# Bug: Substring search -> 'electrician-helper' counts as electrical
# Bug (vi): Tìm chuỗi con -> 'electrician-helper' bị tính là electrical
import numpy as np
import pandas as pd


def solve(technicians):
    out = technicians[["technician_id", "full_name"]].copy()
    parts = technicians["skills"].fillna("").str.split(r"[;,]", regex=True)
    out["skill_count"] = parts.apply(lambda s: len([p for p in s if p.strip()]))
    return out[technicians["skills"].fillna("").str.lower().str.contains("electric")]
