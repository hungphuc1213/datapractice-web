## Hướng làm

1. Cách A: `groupby("gym")[các cột điểm].mean()` rồi đổi tên. Cách B (dùng ở đây): melt sang dạng dài, rồi `pivot_table` về dạng rộng.
2. Hàm mean mặc định bỏ qua NaN, đúng như đề yêu cầu.
3. Làm tròn, xóa tên của columns và reset index.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars="gym", value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score")
    long["aspect"] = long["aspect"].str.replace("score_", "", regex=False)
    out = long.pivot_table(index="gym", columns="aspect", values="score", aggfunc="mean").round(2)
    out.columns.name = None
    return out.reset_index().sort_values("gym")
```

## Lỗi thường gặp

- Điền 0 cho câu bị bỏ qua → kéo điểm vệ sinh xuống
- Dùng trung vị thay vì trung bình

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
