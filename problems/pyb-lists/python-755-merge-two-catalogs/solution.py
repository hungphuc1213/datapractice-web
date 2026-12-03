def merge_catalogs(store_a, store_b):
    merged = []
    for t in store_a + store_b:
        if t not in merged:
            merged.append(t)
    return merged
