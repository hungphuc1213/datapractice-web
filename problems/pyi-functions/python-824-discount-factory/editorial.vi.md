## Hướng làm

1. Định nghĩa hàm bên trong dùng `pct` của hàm bên ngoài (closure).
2. Trả về chính hàm bên trong, không gọi nó.

## Lời giải mẫu

```python
def make_discount(pct):
    def apply(price):
        return round(price * (1 - pct / 100))
    return apply
```

## Lỗi thường gặp

- hàm được trả về cho ra số tiền giảm thay vì giá mới

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_offers` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
