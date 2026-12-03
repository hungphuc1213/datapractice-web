## Hướng làm

1. `set(banned)` một lần; sau đó `v in blocked` là O(1).
2. Đếm lượt bot, lấy tổng trừ đi.

## Lời giải mẫu

```python
def clean_view_count(views, banned):
    blocked = set(banned)
    bots = sum(1 for v in views if v in blocked)
    return (len(views) - bots, bots)
```

## Lỗi thường gặp

- trả về (lượt_bot, lượt_sạch)
- đếm số người dùng khác nhau thay vì lượt xem

## Tự làm lại

Đóng tab này, tự viết lại hàm `clean_view_count` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
