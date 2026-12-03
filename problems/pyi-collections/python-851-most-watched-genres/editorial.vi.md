## Hướng làm

1. `Counter(list)` đếm mọi giá trị.
2. `.most_common(n)` trả về n giá trị đếm lớn nhất, bằng nhau theo thứ tự xuất hiện.

## Lời giải mẫu

```python
from collections import Counter


def top_genres(genres, n):
    return Counter(genres).most_common(n)
```

## Lỗi thường gặp

- lấy n phần tử cuối của most_common(): ít xem nhất
- sắp các thể loại bằng nhau theo tên thay vì thứ tự xuất hiện

## Tự làm lại

Đóng tab này, tự viết lại hàm `top_genres` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
