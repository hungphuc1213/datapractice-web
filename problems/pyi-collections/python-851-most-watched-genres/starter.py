def top_genres(genres, n):
    counts = {}
    for g in genres:
        counts[g] = counts.get(g, 0) + 1
    result = []
    for g, c in counts.items():
        result.append((g, c))
    result.sort(key=lambda x: -x[1])
    return result[:n]
