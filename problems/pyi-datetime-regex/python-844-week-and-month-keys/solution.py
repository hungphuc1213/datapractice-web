from datetime import date


def period_keys(dates):
    out = []
    for d in dates:
        day = date.fromisoformat(d)
        year, week, _ = day.isocalendar()
        out.append((f"{year}-W{week:02d}", d[:7]))
    return out
