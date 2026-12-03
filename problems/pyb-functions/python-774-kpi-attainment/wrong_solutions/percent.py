# Expected verdict: WA
# Bug: returns a percentage (× 100)
# Bug (vi): trả về phần trăm (× 100)
def attainments(reps):
    return {r["name"]: (round(r["actual"] / r["target"] * 100, 3) if r["target"] else None) for r in reps}
