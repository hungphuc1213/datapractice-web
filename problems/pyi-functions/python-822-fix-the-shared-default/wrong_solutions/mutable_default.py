# Expected verdict: WA
# Bug: `booked=[]` is created once and shared by every call
# Bug (vi): `booked=[]` chỉ được tạo một lần và dùng chung cho mọi lần gọi
def book(seat, booked=[]):
    booked.append(seat)
    return booked
