# Expected verdict: WA
# Bug: returning = users with 2+ events (even on the same day)
# Bug (vi): người quay lại = có từ 2 sự kiện (kể cả cùng ngày)
from collections import Counter


def engagement(events):
    t, u, n_ev = Counter(), Counter(), Counter()
    for e in events:
        t[e["title"]] += e["minutes"]
        u[e["user"]] += e["minutes"]
        n_ev[e["user"]] += 1
    top = lambda c: [k for k, _ in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]
    n = len(u)
    return {"top_titles": top(t), "top_users": top(u), "returning_pct": round(100 * sum(1 for x in n_ev.values() if x >= 2) / n, 1),
            "avg_minutes_per_user": round(sum(u.values()) / n, 1)}
