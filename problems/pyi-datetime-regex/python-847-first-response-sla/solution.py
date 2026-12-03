from datetime import datetime


def sla_report(messages):
    opened, first = {}, {}
    for m in messages:
        ts = datetime.strptime(m["sent_at"], "%Y-%m-%d %H:%M")
        if m["sender"] == "customer":
            opened[m["ticket"]] = ts
        elif m["ticket"] not in first or ts < first[m["ticket"]]:
            first[m["ticket"]] = ts
    minutes = [(first[t] - opened[t]).total_seconds() / 60 for t in opened if t in first]
    return {
        "tickets": len(opened),
        "answered": len(minutes),
        "avg_first_response_min": round(sum(minutes) / len(minutes), 1),
        "within_2h_pct": round(100 * sum(1 for x in minutes if x <= 120) / len(opened), 1),
    }
