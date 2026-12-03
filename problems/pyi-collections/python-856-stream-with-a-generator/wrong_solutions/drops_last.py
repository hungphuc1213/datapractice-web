# Expected verdict: WA
# Bug: forgets the last, shorter batch
# Bug (vi): quên lô cuối ngắn hơn
def batches(values, size):
    batch = []
    for v in values:
        batch.append(v)
        if len(batch) == size:
            yield batch
            batch = []
