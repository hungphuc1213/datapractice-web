# Expected verdict: WA
# Bug: uses q < 0: a quantity of 0 is accepted
# Bug (vi): dùng q < 0: số lượng 0 vẫn được chấp nhận
def check_quantities(quantities):
    return ["missing" if q is None else "invalid" if q < 0 else "ok" for q in quantities]
