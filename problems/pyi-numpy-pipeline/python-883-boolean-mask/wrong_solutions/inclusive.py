# Expected verdict: WA
# Bug: uses <= 2 / >= 8
# Bug (vi): dùng <= 2 / >= 8
def out_of_range(temps):
    m = (temps <= 2) | (temps >= 8)
    return (int(m.sum()), round(100 * int(m.sum()) / temps.size, 1))
