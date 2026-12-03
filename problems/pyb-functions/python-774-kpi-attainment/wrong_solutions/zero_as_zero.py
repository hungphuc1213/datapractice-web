# Expected verdict: WA
# Bug: returns 0 for a target of 0 instead of None
# Bug (vi): trả về 0 khi target bằng 0 thay vì None
def attainments(reps):
    return {r["name"]: (round(r["actual"] / r["target"], 3) if r["target"] else 0) for r in reps}
