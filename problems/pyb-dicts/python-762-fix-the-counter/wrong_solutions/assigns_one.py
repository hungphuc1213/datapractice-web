# Expected verdict: WA
# Bug: `counts[it] = 1` overwrites the count instead of adding 1
# Bug (vi): `counts[it] = 1` ghi đè số lượng thay vì cộng thêm 1
def count_items(items):
    counts = {}
    for it in items:
        if it in counts:
            counts[it] = 1
        else:
            counts[it] = 1
    return counts
