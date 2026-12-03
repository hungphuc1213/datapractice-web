## Hướng làm

1. Giữ giá trị tốt nhất và vị trí khi duyệt bằng `enumerate`.
2. Chỉ thay khi một ngày tốt hơn hẳn (`>`).
3. Cộng 1 vào chỉ số để ra số ngày.

## Lời giải mẫu

```python
def best_day(sales):
    best_i, best_v = 0, sales[0]
    for i, v in enumerate(sales):
        if v > best_v:
            best_i, best_v = i, v
    return (best_i + 1, best_v)
```

## Lỗi thường gặp

- dùng >=: trả về ngày tốt nhất cuối cùng thay vì đầu tiên
- trả về chỉ số bắt đầu từ 0 (ngày 1 thành 0)

## Tự làm lại

Đóng tab này, tự viết lại hàm `best_day` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
