def book(seat, booked=None):
    if booked is None:
        booked = []
    booked.append(seat)
    return booked
