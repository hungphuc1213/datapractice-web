from collections import Counter, defaultdict


def top3(counter):
    return [k for k, _ in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]


def engagement(events):
    by_title, by_user, days = Counter(), Counter(), defaultdict(set)
    for e in events:
        by_title[e["title"]] += e["minutes"]
        by_user[e["user"]] += e["minutes"]
        days[e["user"]].add(e["day"])
    users = len(by_user)
    return {
        "top_titles": top3(by_title),
        "top_users": top3(by_user),
        "returning_pct": round(100 * sum(1 for d in days.values() if len(d) >= 2) / users, 1),
        "avg_minutes_per_user": round(sum(by_user.values()) / users, 1),
    }
