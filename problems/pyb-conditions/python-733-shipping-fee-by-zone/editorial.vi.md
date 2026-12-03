## Hướng làm

1. Chuỗi if/elif/else chọn phí cơ bản.
2. Một `if` **riêng** cộng phụ phí.

## Lời giải mẫu

```python
def zone_fees(orders):
    fees = []
    for o in orders:
        if o["zone"] == "inner":
            fee = 15000
        elif o["zone"] == "outer":
            fee = 25000
        else:
            fee = 40000
        if o["weight"] > 3:
            fee += 10000
        fees.append(fee)
    return fees
```

## Lỗi thường gặp

- đặt điều kiện cân nặng chung chuỗi if/elif: kiện nặng mất phí cơ bản
- quên phụ phí kiện nặng

## Tự làm lại

Đóng tab này, tự viết lại hàm `zone_fees` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
