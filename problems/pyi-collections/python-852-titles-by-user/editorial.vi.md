## Hướng làm

1. `defaultdict(list)` tự tạo list rỗng lần đầu một khóa được dùng.
2. Append, rồi tạo dict đã sắp xếp.

## Lời giải mẫu

```python
from collections import defaultdict


def titles_by_user(views):
    history = defaultdict(list)
    for v in views:
        history[v["user"]].append(v["title"])
    return {u: history[u] for u in sorted(history)}
```

## Lỗi thường gặp

- mỗi phim chỉ giữ một lần cho mỗi người (dùng set)
- sắp phim của mỗi người A→Z (mất thứ tự xem)

## Tự làm lại

Đóng tab này, tự viết lại hàm `titles_by_user` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
