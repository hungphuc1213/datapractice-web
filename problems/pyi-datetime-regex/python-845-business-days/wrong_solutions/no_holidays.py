# Expected verdict: WA
# Bug: ignores holidays
# Bug (vi): bỏ qua ngày lễ
from datetime import date, timedelta


def business_days(start, end, holidays):
    day, last = date.fromisoformat(start), date.fromisoformat(end)
    n = 0
    while day <= last:
        n += day.weekday() < 5
        day += timedelta(days=1)
    return n
