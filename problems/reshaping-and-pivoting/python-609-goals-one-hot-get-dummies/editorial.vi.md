## Hướng làm

1. `Series.str.get_dummies(sep="|")` tách mỗi ô và tạo mỗi giá trị khác nhau một cột chỉ báo, bằng 1 khi có.
2. Đổi tên cột bằng list comprehension.
3. `pd.concat([...], axis=1)` đặt `member_id` và các cột chỉ báo cạnh nhau (cùng index).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    d = member_survey["goals"].str.get_dummies(sep="|")
    d.columns = ["goal_" + c.replace(" ", "_") for c in d.columns]
    return pd.concat([member_survey[["member_id"]], d], axis=1)
```

## Lỗi thường gặp

- pd.get_dummies trên nguyên chuỗi → mỗi tổ hợp mục tiêu một cột
- Quên tiền tố goal_ và dấu gạch dưới

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
