def weekly_report(sales, target):
    report = []
    for w in range(4):
        start = w * 7
        week = sales[start:start + 7]
        best = 0
        for i in range(1, 7):
            if week[i] > week[best]:
                best = i
        on_target = 0
        for s in week:
            if s >= target:
                on_target += 1
        report.append({"week": w + 1, "total": sum(week), "best_day": start + best + 1,
                       "days_on_target": on_target})
    return report
