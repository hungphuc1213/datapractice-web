## Hướng làm

1. Dấu `*` đứng riêng trong chữ ký làm mọi tham số phía sau phải truyền theo tên.
2. Chọn mức giảm lớn hơn bằng biểu thức điều kiện.

## Lời giải mẫu

```python
def ticket_price(base, *, member=False, student=False):
    discount = 0.2 if student else 0.1 if member else 0
    return round(base * (1 - discount))
```

## Lỗi thường gặp

- cờ là tham số thường: vẫn gọi theo vị trí được
- cộng dồn hai mức giảm (30%)

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_prices` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
