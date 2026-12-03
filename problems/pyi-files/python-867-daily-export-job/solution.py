import json


def daily_csv(pages_json):
    totals = {}
    for page in json.loads(pages_json):
        for o in page["orders"]:
            if o["status"] != "delivered":
                continue
            day = o["created_at"][:10]
            count, revenue = totals.get(day, (0, 0))
            totals[day] = (count + 1, revenue + o["amount"])
    lines = ["date,orders,revenue"]
    for day in sorted(totals):
        lines.append(f"{day},{totals[day][0]},{totals[day][1]}")
    return lines
