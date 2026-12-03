# Expected verdict: WA
# Bug: takes [-3:] of the ascending list: right books, wrong order
# Bug (vi): lấy [-3:] của list tăng dần: đúng sách nhưng sai thứ tự
def top3(prices):
    return sorted(prices)[-3:]
