## Hướng làm

1. `sorted(prices, reverse=True)` trả về list mới từ cao đến thấp.
2. `[:3]` lấy ba phần tử đầu.

## Lời giải mẫu

```python
def top3(prices):
    ordered = sorted(prices, reverse=True)
    return ordered[:3]
```

## Lỗi thường gặp

- quên reverse=True: trả về 3 cuốn rẻ nhất
- lấy [-3:] của list tăng dần: đúng sách nhưng sai thứ tự

## Tự làm lại

Đóng tab này, tự viết lại hàm `top3` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
