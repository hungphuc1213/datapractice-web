# Expected verdict: WA
# Bug: checks Silver first: every Gold customer stops at the Silver test
# Bug (vi): kiểm Silver trước: khách Gold dừng ở điều kiện Silver
def tiers(spends):
    result = []
    for s in spends:
        if s >= 5_000_000:
            result.append("Silver")
        elif s >= 10_000_000:
            result.append("Gold")
        else:
            result.append("Member")
    return result
