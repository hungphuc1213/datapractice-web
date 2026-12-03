## Approach

1. Loop over the 4 weeks with `range(4)`; week w covers `sales[w*7 : w*7 + 7]`.
2. Inside, find the best position and count the days on target.
3. Convert the position in the week to a day of the month: `w*7 + position + 1`.

## Reference solution

```python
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
```

## Common mistakes

- best_day is the position inside the week (1-7), not the day number of the month
- slices sales[start:start + 6]: each week misses its last day

## Try it yourself

Close this tab, rewrite `weekly_report` from memory, **Run** it on the sample data and **Submit**.
