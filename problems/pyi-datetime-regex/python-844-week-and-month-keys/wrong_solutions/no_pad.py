# Expected verdict: WA
# Bug: week without leading zero ('2026-W3')
# Bug (vi): tuần không có số 0 đứng đầu ('2026-W3')
from datetime import date


def period_keys(dates):
    out = []
    for d in dates:
        y, w, _ = date.fromisoformat(d).isocalendar()
        out.append((f"{y}-W{w}", d[:7]))
    return out
