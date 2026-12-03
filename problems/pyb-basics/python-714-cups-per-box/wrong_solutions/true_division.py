# Expected verdict: WA
# Bug: uses / instead of //: 12.5 boxes is not a number of full boxes
# Bug (vi): dùng / thay vì //: 12.5 hộp không phải số hộp đầy
def pack_cups(cups, box_size):
    return (cups / box_size, cups % box_size)
