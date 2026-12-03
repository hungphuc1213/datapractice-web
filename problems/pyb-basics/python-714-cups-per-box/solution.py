def pack_cups(cups, box_size):
    full_boxes = cups // box_size
    cups_left = cups % box_size
    return (full_boxes, cups_left)
