## Hướng làm

1. `min()` và `max()` dùng được trên list.
2. Trả ba giá trị trong một tuple, đúng thứ tự yêu cầu.

## Lời giải mẫu

```python
def price_range(prices):
    low = min(prices)
    high = max(prices)
    return (low, high, high - low)
```

## Lỗi thường gặp

- dùng phần tử đầu và cuối thay vì min và max
- tính low - high (số âm)

## Tự làm lại

Đóng tab này, tự viết lại hàm `price_range` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
