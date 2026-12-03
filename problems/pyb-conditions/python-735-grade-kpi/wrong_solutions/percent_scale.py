# Expected verdict: WA
# Bug: compares with 100 / 90 / 75 as if the values were percents
# Bug (vi): so sánh với 100 / 90 / 75 như thể giá trị là phần trăm
def kpi_grades(attainments):
    out = []
    for a in attainments:
        out.append("A" if a >= 100 else "B" if a >= 90 else "C" if a >= 75 else "D")
    return out
