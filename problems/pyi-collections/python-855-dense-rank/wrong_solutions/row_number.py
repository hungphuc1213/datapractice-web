# Expected verdict: WA
# Bug: rank = position (1, 2, 3...) even when views are equal
# Bug (vi): hạng = vị trí (1, 2, 3...) kể cả khi lượt xem bằng nhau
def dense_rank(shows):
    ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
    return [(i + 1, s["title"], s["views"]) for i, s in enumerate(ordered)]
