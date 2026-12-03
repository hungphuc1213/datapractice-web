# Expected verdict: WA
# Bug: commission() prints the value instead of returning it: every item becomes None
# Bug (vi): commission() in ra giá trị thay vì return: mọi phần tử thành None
def commission(amount):
    print(round(amount * 0.05))


def commissions(sales):
    return [commission(s) for s in sales]
