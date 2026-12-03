## Hướng làm

1. Gắn thể loại cho mỗi đánh giá bằng một lần merge.
2. Tổng hợp hai lần từ cùng các dòng đánh giá: theo nội dung và theo thể loại. Cả hai kết quả có cột `avg`.
3. Merge chúng theo `genre` sẽ tạo `avg_x`/`avg_y`; `suffixes=("_title", "_genre")` cho ra tên có nghĩa.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(ratings, titles):
    r = ratings.merge(titles, on="title_id", how="inner")
    t = r.groupby(["title_id", "title_name", "genre"], as_index=False).agg(avg=("rating", "mean"))
    g = r.groupby("genre", as_index=False).agg(avg=("rating", "mean"))
    out = t.merge(g, on="genre", suffixes=("_title", "_genre"))
    out["diff"] = (out["avg_title"] - out["avg_genre"]).round(2)
    out["avg_title"] = out["avg_title"].round(2)
    out["avg_genre"] = out["avg_genre"].round(2)
    return out.sort_values(["diff", "title_id"], ascending=[False, True])[["title_id", "title_name", "genre", "avg_title", "avg_genre", "diff"]]
```

## Lỗi thường gặp

- Trung bình thể loại = trung bình các trung bình nội dung → nội dung ít đánh giá nặng ngang nội dung phổ biến
- Làm tròn diff 1 chữ số thập phân thay vì 2

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
