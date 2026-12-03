# Expected verdict: WA
# Bug: uses the last agent message instead of the first
# Bug (vi): dùng tin nhắn agent cuối cùng thay vì đầu tiên
from datetime import datetime


def sla_report(messages):
    opened, reply = {}, {}
    for m in messages:
        ts = datetime.strptime(m["sent_at"], "%Y-%m-%d %H:%M")
        if m["sender"] == "customer":
            opened[m["ticket"]] = ts
        elif m["ticket"] not in reply or ts > reply[m["ticket"]]:
            reply[m["ticket"]] = ts
    mins = [(reply[t] - opened[t]).total_seconds() / 60 for t in opened if t in reply]
    return {"tickets": len(opened), "answered": len(mins), "avg_first_response_min": round(sum(mins) / len(mins), 1),
            "within_2h_pct": round(100 * sum(1 for x in mins if x <= 120) / len(opened), 1)}
