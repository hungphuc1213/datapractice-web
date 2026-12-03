# Expected verdict: WA
# Bug: uses sorted(set(...)): no duplicates but the order changes
# Bug (vi): dùng sorted(set(...)): hết trùng nhưng sai thứ tự
def merge_catalogs(store_a, store_b):
    return sorted(set(store_a + store_b))
