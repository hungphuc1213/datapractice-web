# Expected verdict: WA
# Bug: removes '.' before handling '.00': '99,000.00' becomes 9900000
# Bug (vi): bỏ '.' trước khi xử lý '.00': '99,000.00' thành 9900000
def parse_amounts(texts):
    out = []
    for t in texts:
        s = t.strip().replace("VND", "").replace("đ", "").replace(".", "").replace(",", "").strip()
        try:
            out.append(int(s))
        except ValueError:
            out.append(None)
    return out
