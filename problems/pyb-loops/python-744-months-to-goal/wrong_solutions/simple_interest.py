# Expected verdict: WA
# Bug: adds interest only on the deposits of the month, not on the balance
# Bug (vi): chỉ tính lãi trên tiền gửi tháng đó, không trên số dư
def months_to_goal(deposit, rate, goal):
    balance, months = 0, 0
    while balance < goal:
        balance = balance + deposit * (1 + rate)
        months += 1
    return months
