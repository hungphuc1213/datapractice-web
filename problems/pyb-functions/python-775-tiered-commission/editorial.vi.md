## Hướng làm

1. Tách doanh số thành ba bậc bằng `min` / `max`.
2. Nhân từng phần với mức của nó rồi cộng lại.
3. Viết thành hàm phụ `tiered_commission(amount)`; bạn sẽ dùng lại nó.

## Lời giải mẫu

```python
def tiered_commission(amount):
    first = min(amount, 50_000_000) * 0.03
    second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
    third = max(amount - 100_000_000, 0) * 0.07
    return round(first + second + third)


def tiered_commissions(sales):
    return [tiered_commission(s) for s in sales]
```

## Lỗi thường gặp

- áp một mức cho toàn bộ doanh số (7% cho tất cả nếu trên 100 triệu)
- bậc 5% không bị giới hạn ở 50.000.000 đ

## Tự làm lại

Đóng tab này, tự viết lại hàm `tiered_commissions` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
