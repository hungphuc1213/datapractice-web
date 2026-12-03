# Expected verdict: WA
# Bug: stops before the end date (day < last)
# Bug (vi): dừng trước ngày cuối (day < last)
from datetime import date, timedelta


def business_days(start, end, holidays):
    day, last = date.fromisoformat(start), date.fromisoformat(end)
    off = {date.fromisoformat(h) for h in holidays}
    n = 0
    while day < last:
        n += day.weekday() < 5 and day not in off
        day += timedelta(days=1)
    return n
