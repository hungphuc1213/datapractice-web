## Hướng làm

1. `melt` biến cột thành dòng: `id_vars` giữ nguyên, mỗi cột trong `value_vars` thành một dòng với tên cột ở `var_name` và giá trị ở `value_name`.
2. Bỏ tiền tố bằng `str.replace("score_", "")`.
3. Bỏ điểm bị thiếu và sắp xếp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars=["member_id", "gym"], value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score")
    long["aspect"] = long["aspect"].str.replace("score_", "", regex=False)
    long = long.dropna(subset=["score"])
    return long.sort_values(["member_id", "aspect"])
```

## Lỗi thường gặp

- Giữ câu hỏi bị bỏ qua thành dòng NaN
- Giữ tiền tố 'score_' trong aspect

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
