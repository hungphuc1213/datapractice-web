## Hướng làm

1. Đặt phép chia trong `try`, trả về None trong `except ZeroDivisionError`.

## Lời giải mẫu

```python
def success_rates(pairs):
    rates = []
    for p in pairs:
        try:
            rates.append(round(p["success"] / p["total"], 4))
        except ZeroDivisionError:
            rates.append(None)
    return rates
```

## Lỗi thường gặp

- dùng 0 thay vì None khi chưa có lượt nào

## Tự làm lại

Đóng tab này, tự viết lại hàm `success_rates` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
