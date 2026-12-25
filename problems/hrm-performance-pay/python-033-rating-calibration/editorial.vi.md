## Hướng làm

1. `transform` ghi giá trị của team vào từng dòng.
2. Bảo vệ phép chia khi độ lệch chuẩn bằng 0.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(ratings):
    d = ratings.copy()
    g = d.groupby("manager")["rating"]
    mean, sd = g.transform("mean"), g.transform(lambda s: s.std(ddof=1))
    z = ((d["rating"] - mean) / sd.where(sd > 0)).fillna(0)
    d["manager_avg"] = mean.round(2)
    d["z_score"] = z.round(2)
    d["discuss"] = np.select([z >= 1, z <= -1], ["above team", "below team"], "")
    return d[d["discuss"] != ""].sort_values(["z_score", "employee_id"], ascending=[False, True])[["employee_id", "manager", "rating", "manager_avg", "z_score", "discuss"]]
```

## Lỗi thường gặp

- So với toàn công ty: ai thuộc quản lý nghiêm khắc cũng trông yếu
- Chỉ liệt kê người yếu, quên người giỏi của quản lý nghiêm khắc

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
