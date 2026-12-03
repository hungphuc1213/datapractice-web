## Hướng làm

1. Tạo cả hai nguồn thành Series có index là `user_id`.
2. Với phương án dự phòng: gắn thể loại, sắp theo người dùng, số sao (giảm dần) và title_id, rồi `drop_duplicates("user_id")` giữ dòng đầu của mỗi người.
3. `a.combine_first(b)` giữ `a` và lấp giá trị thiếu từ `b` (khớp theo index); sau đó `reindex` về thứ tự của users.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(users, ratings, titles):
    crm = pd.Series(np.where(users["user_id"] % 2 == 0, "Drama", None), index=users["user_id"])
    r = ratings.merge(titles[["title_id", "genre"]], on="title_id").sort_values(["user_id", "rating", "title_id"], ascending=[True, False, True])
    fallback = r.drop_duplicates("user_id").set_index("user_id")["genre"]
    fav = crm.combine_first(fallback).reindex(users["user_id"])
    return pd.DataFrame({"user_id": users["user_id"].values, "favourite_genre": fav.values})
```

## Lỗi thường gặp

- fallback.combine_first(crm) → thể loại từ đánh giá ghi đè giá trị CRM
- Sắp đánh giá tăng dần → chọn nội dung bị chấm thấp nhất

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
