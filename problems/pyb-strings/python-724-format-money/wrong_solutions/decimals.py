# Expected verdict: WA
# Bug: uses {a:,.2f}: shows '.00' that invoices do not have
# Bug (vi): dùng {a:,.2f}: hiện '.00' mà hóa đơn không có
def format_vnd(amounts):
    return [f"{a:,.2f} đ" for a in amounts]
