## Hướng làm

1. `if v >= 300000:` là trường hợp miễn phí.
2. `else` là mọi đơn còn lại.

## Lời giải mẫu

```python
def shipping_fees(order_values):
    fees = []
    for v in order_values:
        if v >= 300000:
            fees.append(0)
        else:
            fees.append(30000)
    return fees
```

## Lỗi thường gặp

- dùng > thay vì >=: đơn 300.000 đ vẫn bị tính phí
- điều kiện bị đảo: đơn lớn trả phí, đơn nhỏ miễn phí

## Tự làm lại

Đóng tab này, tự viết lại hàm `shipping_fees` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
