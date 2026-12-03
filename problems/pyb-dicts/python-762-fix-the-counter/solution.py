def count_items(items):
    counts = {}
    for it in items:
        if it in counts:
            counts[it] += 1
        else:
            counts[it] = 1
    return counts
