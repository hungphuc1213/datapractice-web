# Expected verdict: WA
# Bug: forgets the thousands separator: '1250000 đ'
# Bug (vi): quên dấu phân cách hàng nghìn: '1250000 đ'
def format_vnd(amounts):
    return [f"{a} đ" for a in amounts]
