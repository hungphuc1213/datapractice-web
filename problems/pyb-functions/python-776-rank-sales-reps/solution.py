def rank_reps(reps):
    rows = [(r["name"], round(r["actual"] / r["target"], 3)) for r in reps]
    return sorted(rows, key=lambda x: (-x[1], x[0]))
