## Hướng làm

1. Sắp bằng khóa tuple.
2. Chỉ tăng hạng khi lượt xem thay đổi.

## Lời giải mẫu

```python
def dense_rank(shows):
    ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
    result, rank, previous = [], 0, None
    for s in ordered:
        if s["views"] != previous:
            rank += 1
            previous = s["views"]
        result.append((rank, s["title"], s["views"]))
    return result
```

## Lỗi thường gặp

- hạng = vị trí (1, 2, 3...) kể cả khi lượt xem bằng nhau
- hạng chuẩn có bỏ số (1, 1, 3)

## Tự làm lại

Đóng tab này, tự viết lại hàm `dense_rank` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
