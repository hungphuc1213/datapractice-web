# Expected verdict: WA
# Bug: keeps each title once per user (set)
# Bug (vi): mỗi phim chỉ giữ một lần cho mỗi người (dùng set)
def titles_by_user(views):
    h = {}
    for v in views:
        h.setdefault(v["user"], [])
        if v["title"] not in h[v["user"]]:
            h[v["user"]].append(v["title"])
    return {u: h[u] for u in sorted(h)}
