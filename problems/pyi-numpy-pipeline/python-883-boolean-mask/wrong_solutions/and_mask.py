# Expected verdict: WA
# Bug: uses & instead of |: no reading is below 2 and above 8
# Bug (vi): dùng & thay vì |: không số đo nào vừa dưới 2 vừa trên 8
def out_of_range(temps):
    m = (temps < 2) & (temps > 8)
    return (int(m.sum()), round(100 * int(m.sum()) / temps.size, 1))
