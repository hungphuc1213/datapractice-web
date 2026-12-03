# Expected verdict: WA
# Bug: slides by one value (windows instead of batches)
# Bug (vi): trượt từng giá trị một (cửa sổ thay vì lô)
def batches(values, size):
    for i in range(0, len(values) - size + 1):
        yield values[i:i + size]
