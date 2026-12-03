# Expected verdict: WA
# Bug: ranks by actual sales
# Bug (vi): xếp theo doanh số tuyệt đối
def rank_reps(reps):
    ordered = sorted(reps, key=lambda r: (-r["actual"], r["name"]))
    return [(r["name"], round(r["actual"] / r["target"], 3)) for r in ordered]
