## Hướng làm

1. `str.split("|")` biến mỗi ô thành một list.
2. `explode("goal")` tạo mỗi phần tử list một dòng, lặp lại các cột khác.
3. Bỏ các cặp (hội viên, mục tiêu) trùng, rồi `value_counts()`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    g = member_survey[["member_id", "goals"]].dropna()
    g = g.assign(goal=g["goals"].str.split("|")).explode("goal").drop_duplicates(["member_id", "goal"])
    out = g["goal"].value_counts().rename_axis("goal").reset_index(name="members")
    return out.sort_values(["members", "goal"], ascending=[False, True])
```

## Lỗi thường gặp

- Không bỏ trùng → mục tiêu chọn hai lần bị tính hai lần
- Đếm nguyên chuỗi mục tiêu thay vì từng mục tiêu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
