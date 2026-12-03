# Expected verdict: WA
# Bug: ranks titles by number of views instead of minutes
# Bug (vi): xếp hạng phim theo số lượt xem thay vì số phút
from collections import Counter, defaultdict


def engagement(events):
    t, u, d = Counter(), Counter(), defaultdict(set)
    for e in events:
        t[e["title"]] += 1
        u[e["user"]] += e["minutes"]
        d[e["user"]].add(e["day"])
    top = lambda c: [k for k, _ in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]
    n = len(u)
    return {"top_titles": top(t), "top_users": top(u), "returning_pct": round(100 * sum(1 for x in d.values() if len(x) >= 2) / n, 1),
            "avg_minutes_per_user": round(sum(u.values()) / n, 1)}
