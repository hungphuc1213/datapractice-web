# Expected verdict: WA
# Bug: default rate 0.2 (20%) instead of 0.02
# Bug (vi): tỷ lệ mặc định 0.2 (20%) thay vì 0.02
def bonuses(sales, rate=0.2):
    return [round(s * rate) for s in sales]
