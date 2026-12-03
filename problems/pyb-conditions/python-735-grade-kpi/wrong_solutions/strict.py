# Expected verdict: WA
# Bug: uses > at the boundaries: exactly 100% becomes B
# Bug (vi): dùng > ở các ngưỡng: đúng 100% thành B
def kpi_grades(attainments):
    out = []
    for a in attainments:
        if a > 1.0:
            out.append("A")
        elif a > 0.9:
            out.append("B")
        elif a > 0.75:
            out.append("C")
        else:
            out.append("D")
    return out
