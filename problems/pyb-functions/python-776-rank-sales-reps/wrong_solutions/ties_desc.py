# Expected verdict: WA
# Bug: uses reverse=True on (attainment, name): ties come Z→A
# Bug (vi): dùng reverse=True trên (tỷ lệ, tên): khi bằng nhau tên xếp Z→A
def rank_reps(reps):
    rows = [(r["name"], round(r["actual"] / r["target"], 3)) for r in reps]
    return sorted(rows, key=lambda x: (x[1], x[0]), reverse=True)
