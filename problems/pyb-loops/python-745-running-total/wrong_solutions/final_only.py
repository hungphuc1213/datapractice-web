# Expected verdict: WA
# Bug: returns only the final total
# Bug (vi): chỉ trả về tổng cuối
def running_total(sales):
    total = 0
    for s in sales:
        total += s
    return [total]
