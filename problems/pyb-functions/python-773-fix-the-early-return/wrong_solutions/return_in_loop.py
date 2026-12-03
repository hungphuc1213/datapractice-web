# Expected verdict: WA
# Bug: `return` is inside the loop: the function stops after the first rep
# Bug (vi): `return` nằm trong vòng lặp: hàm dừng sau nhân viên đầu tiên
def team_sales(reps):
    total = 0
    for r in reps:
        total += r["actual"]
        return total
