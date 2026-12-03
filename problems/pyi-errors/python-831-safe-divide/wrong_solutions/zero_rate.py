# Expected verdict: WA
# Bug: uses 0 instead of None when there are no attempts
# Bug (vi): dùng 0 thay vì None khi chưa có lượt nào
def success_rates(pairs):
    return [round(p["success"] / p["total"], 4) if p["total"] else 0 for p in pairs]
