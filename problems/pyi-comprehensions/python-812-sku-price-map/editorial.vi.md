## Hướng làm

1. `zip(a, b)` đi song song hai list: (a[0], b[0]), (a[1], b[1])...
2. Biến các cặp thành dict.

## Lời giải mẫu

```python
def price_map(skus, prices):
    return {s: p for s, p in zip(skus, prices)}
```

## Lỗi thường gặp

- hai mệnh đề `for` ghép mọi sku với mọi giá: mỗi sku giữ giá cuối cùng
- đảo khóa và giá trị

## Tự làm lại

Đóng tab này, tự viết lại hàm `price_map` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
