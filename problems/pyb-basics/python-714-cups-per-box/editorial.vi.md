## Hướng làm

1. `cups // box_size` cho số hộp đầy.
2. `cups % box_size` cho phần dư.
3. Trả về cả hai trong một tuple, đúng thứ tự.

## Lời giải mẫu

```python
def pack_cups(cups, box_size):
    full_boxes = cups // box_size
    cups_left = cups % box_size
    return (full_boxes, cups_left)
```

## Lỗi thường gặp

- dùng / thay vì //: 12.5 hộp không phải số hộp đầy
- trả về hai số sai thứ tự

## Tự làm lại

Đóng tab này, tự viết lại hàm `pack_cups` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
