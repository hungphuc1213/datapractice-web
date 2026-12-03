## Hướng làm

1. `*` và `/` được tính trước `-`: đặt `1 - pct / 100` trong ngoặc.
2. Sau đó nhân và làm tròn.

## Lời giải mẫu

```python
def price_after_discount(price, pct):
    return round(price * (1 - pct / 100))
```

## Lỗi thường gặp

- thứ tự ưu tiên phép toán: price * 1 - pct / 100 chỉ trừ đi một số rất nhỏ thay vì phần trăm
- trừ thẳng số phần trăm như tiền (price - pct)

## Tự làm lại

Đóng tab này, tự viết lại hàm `price_after_discount` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
