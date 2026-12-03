from datetime import datetime


def to_iso(dates):
    return [datetime.strptime(d, "%d/%m/%Y").strftime("%Y-%m-%d") for d in dates]
