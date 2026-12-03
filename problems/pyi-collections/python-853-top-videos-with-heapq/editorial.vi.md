## Hướng làm

1. `heapq.nlargest(n, items, key=...)` trả về n phần tử lớn nhất theo khóa.
2. Để "tên A→Z" trong khóa lấy lớn nhất, đảo dấu các ký tự (hoặc sắp lại 5 kết quả bằng khóa tuple).

## Lời giải mẫu

```python
import heapq


def top_videos(videos):
    best = heapq.nlargest(5, videos, key=lambda v: (v["views"], [-ord(c) for c in v["title"]]))
    return [(v["title"], v["views"]) for v in best]
```

## Lỗi thường gặp

- key chỉ có views: bằng nhau theo thứ tự heap, không theo tên A→Z
- key=title: lấy 5 tên cuối bảng chữ cái, không phải nhiều lượt xem nhất

## Tự làm lại

Đóng tab này, tự viết lại hàm `top_videos` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
