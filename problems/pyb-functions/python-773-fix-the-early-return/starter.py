def team_sales(reps):
    total = 0
    for r in reps:
        total += r["actual"]
        return total
