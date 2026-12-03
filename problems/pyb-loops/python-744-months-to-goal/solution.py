def months_to_goal(deposit, rate, goal):
    balance = 0
    months = 0
    while balance < goal:
        balance = balance * (1 + rate) + deposit
        months += 1
    return months
