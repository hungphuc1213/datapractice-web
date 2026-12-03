## Hướng làm

1. `*prices` gom mọi đối số vị trí vào một tuple.
2. `len(prices)` là số người trong nhóm.

## Lời giải mẫu

```python
def group_price(*prices):
    total = sum(prices)
    if len(prices) >= 4:
        total = total * 0.9
    return round(total)
```

## Lỗi thường gặp

- giảm giá từ 3 vé
- trả về giá vé trung bình

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_groups` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
