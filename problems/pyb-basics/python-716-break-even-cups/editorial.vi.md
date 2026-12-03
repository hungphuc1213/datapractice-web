## Hướng làm

1. Tính lãi của một ly.
2. Lấy chi phí cố định chia cho lãi đó.
3. Làm tròn lên bằng `math.ceil` (thêm `import math`).

## Lời giải mẫu

```python
import math


def break_even(fixed_cost, price, unit_cost):
    profit_per_cup = price - unit_cost
    return math.ceil(fixed_cost / profit_per_cup)
```

## Lỗi thường gặp

- dùng round(): 1250.3 ly thành 1250, chưa đủ bù chi phí
- chia cho giá bán thay vì lãi mỗi ly

## Tự làm lại

Đóng tab này, tự viết lại hàm `break_even` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
