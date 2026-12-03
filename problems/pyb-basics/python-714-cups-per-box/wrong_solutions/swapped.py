# Expected verdict: WA
# Bug: returns the two numbers in the wrong order
# Bug (vi): trả về hai số sai thứ tự
def pack_cups(cups, box_size):
    return (cups % box_size, cups // box_size)
