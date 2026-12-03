## Approach

1. Parse every timestamp once.
2. Keep the opening time and the earliest agent time per ticket in two dicts.
3. Subtracting datetimes gives a timedelta: `.total_seconds() / 60`.

## Reference solution

```python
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
```

## Common mistakes

- uses the last agent message instead of the first
- within_2h_pct divides by answered tickets instead of all tickets

## Try it yourself

Close this tab, rewrite `sla_report` from memory, **Run** it on the sample data and **Submit**.
