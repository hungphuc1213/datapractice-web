def dense_rank(shows):
    ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
    result, rank, previous = [], 0, None
    for s in ordered:
        if s["views"] != previous:
            rank += 1
            previous = s["views"]
        result.append((rank, s["title"], s["views"]))
    return result
