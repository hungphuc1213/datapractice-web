# Expected verdict: WA
# Bug: sorts each user's titles A→Z (loses the viewing order)
# Bug (vi): sắp phim của mỗi người A→Z (mất thứ tự xem)
from collections import defaultdict


def titles_by_user(views):
    h = defaultdict(list)
    for v in views:
        h[v["user"]].append(v["title"])
    return {u: sorted(h[u]) for u in sorted(h)}
