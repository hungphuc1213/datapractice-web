# Expected verdict: WA
# Bug: parses with %m/%d/%Y: day and month swapped
# Bug (vi): đọc bằng %m/%d/%Y: đảo ngày và tháng
def to_iso(dates):
    out = []
    for d in dates:
        a, b, y = d.split("/")
        out.append(f"{y}-{a}-{b}")
    return out
