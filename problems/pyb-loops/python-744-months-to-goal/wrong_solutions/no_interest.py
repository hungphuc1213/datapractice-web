# Expected verdict: WA
# Bug: ignores interest: only adds the deposits
# Bug (vi): bỏ qua lãi: chỉ cộng tiền gửi
def months_to_goal(deposit, rate, goal):
    balance, months = 0, 0
    while balance < goal:
        balance += deposit
        months += 1
    return months
