# Expected verdict: WA
# Bug: standard rank with gaps (1, 1, 3)
# Bug (vi): hạng chuẩn có bỏ số (1, 1, 3)
def dense_rank(shows):
    ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
    out, rank = [], 0
    for i, s in enumerate(ordered):
        if i == 0 or s["views"] != ordered[i - 1]["views"]:
            rank = i + 1
        out.append((rank, s["title"], s["views"]))
    return out
