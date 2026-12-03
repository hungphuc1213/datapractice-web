from collections import defaultdict


def titles_by_user(views):
    history = defaultdict(list)
    for v in views:
        history[v["user"]].append(v["title"])
    return {u: history[u] for u in sorted(history)}
