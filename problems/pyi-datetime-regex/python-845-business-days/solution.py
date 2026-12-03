from datetime import date, timedelta


def business_days(start, end, holidays):
    day = date.fromisoformat(start)
    last = date.fromisoformat(end)
    off = {date.fromisoformat(h) for h in holidays}
    count = 0
    while day <= last:
        if day.weekday() < 5 and day not in off:
            count += 1
        day += timedelta(days=1)
    return count
