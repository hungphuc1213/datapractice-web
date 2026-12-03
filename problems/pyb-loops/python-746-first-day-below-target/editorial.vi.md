## Hướng làm

1. `enumerate(sales, start=1)` cho số ngày bắt đầu từ 1.
2. `return` trong vòng lặp dừng ở ngày đầu tiên thỏa.
3. Sau vòng lặp nghĩa là không tìm thấy: trả về -1.

## Lời giải mẫu

```python
def first_below(sales, target):
    for i, s in enumerate(sales, start=1):
        if s < target:
            return i
    return -1
```

## Lỗi thường gặp

- vẫn lặp tiếp: trả về ngày dưới mục tiêu cuối cùng
- trả về vị trí bắt đầu từ 0

## Tự làm lại

Đóng tab này, tự viết lại hàm `first_below` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
