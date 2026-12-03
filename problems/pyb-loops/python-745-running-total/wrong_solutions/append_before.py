# Expected verdict: WA
# Bug: appends before adding: shifted by one day and starts at 0
# Bug (vi): append trước khi cộng: lệch một ngày và bắt đầu từ 0
def running_total(sales):
    result, total = [], 0
    for s in sales:
        result.append(total)
        total += s
    return result
