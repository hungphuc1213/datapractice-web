# Expected verdict: WA
# Bug: within_2h_pct divides by answered tickets instead of all tickets
# Bug (vi): within_2h_pct chia cho số ticket đã trả lời thay vì tổng ticket
from datetime import datetime


def sla_report(messages):
    opened, first = {}, {}
    for m in messages:
        ts = datetime.strptime(m["sent_at"], "%Y-%m-%d %H:%M")
        if m["sender"] == "customer":
            opened[m["ticket"]] = ts
        elif m["ticket"] not in first or ts < first[m["ticket"]]:
            first[m["ticket"]] = ts
    mins = [(first[t] - opened[t]).total_seconds() / 60 for t in opened if t in first]
    return {"tickets": len(opened), "answered": len(mins), "avg_first_response_min": round(sum(mins) / len(mins), 1),
            "within_2h_pct": round(100 * sum(1 for x in mins if x <= 120) / len(mins), 1)}
