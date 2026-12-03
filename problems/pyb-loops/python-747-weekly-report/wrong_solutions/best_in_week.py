# Expected verdict: WA
# Bug: best_day is the position inside the week (1-7), not the day number of the month
# Bug (vi): best_day là vị trí trong tuần (1-7), không phải số ngày trong tháng
def weekly_report(sales, target):
    report = []
    for w in range(4):
        week = sales[w * 7:w * 7 + 7]
        best = week.index(max(week))
        report.append({"week": w + 1, "total": sum(week), "best_day": best + 1,
                       "days_on_target": sum(1 for s in week if s >= target)})
    return report
