## Hướng làm

1. `def f(x, rate=0.02):` làm `rate` thành tham số tùy chọn.
2. Dùng `rate` trong phép tính.

## Lời giải mẫu

```python
def bonuses(sales, rate=0.02):
    return [round(s * rate) for s in sales]
```

## Lỗi thường gặp

- tỷ lệ mặc định 0.2 (20%) thay vì 0.02

## Tự làm lại

Đóng tab này, tự viết lại hàm `bonuses` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
