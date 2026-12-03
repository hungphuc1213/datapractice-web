## Hướng làm

1. Xử lý trường hợp rỗng trước: `if len(sales) == 0: return 0`.
2. Chia cho `len(sales)`, không phải `len(sales) - 1`.

## Lời giải mẫu

```python
def average_sales(sales):
    if len(sales) == 0:
        return 0
    total = 0
    for s in sales:
        total += s
    return round(total / len(sales))
```

## Lỗi thường gặp

- chia cho len(sales) - 1

## Tự làm lại

Đóng tab này, tự viết lại hàm `average_sales` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
