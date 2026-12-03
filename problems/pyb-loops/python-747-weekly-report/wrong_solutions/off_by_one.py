# Expected verdict: WA
# Bug: slices sales[start:start + 6]: each week misses its last day
# Bug (vi): cắt sales[start:start + 6]: mỗi tuần thiếu ngày cuối
def weekly_report(sales, target):
    report = []
    for w in range(4):
        start = w * 7
        week = sales[start:start + 6]
        best = week.index(max(week))
        report.append({"week": w + 1, "total": sum(week), "best_day": start + best + 1,
                       "days_on_target": sum(1 for s in week if s >= target)})
    return report
