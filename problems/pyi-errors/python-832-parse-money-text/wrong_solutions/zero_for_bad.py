# Expected verdict: WA
# Bug: returns 0 for text that is not a number
# Bug (vi): trả về 0 cho chuỗi không phải số
def parse_amounts(texts):
    out = []
    for t in texts:
        s = t.strip().replace("VND", "").replace("đ", "").strip()
        s = s[:-3] if s.endswith(".00") else s
        try:
            out.append(int(s.replace(".", "").replace(",", "")))
        except ValueError:
            out.append(0)
    return out
