## Hướng làm

1. Pivot bảng lượt tập thành mỗi hội viên một dòng, mỗi lớp một cột.
2. Tính theo dòng `sum(axis=1)` và `idxmax(axis=1)` trên các cột lớp (cột theo bảng chữ cái nên trường hợp bằng nhau chọn cột đầu).
3. Melt khảo sát sang dạng dài, tính trung bình theo hội viên (bỏ qua NaN), và `map` vào index hội viên.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(class_attendance, member_survey):
    wide = class_attendance.pivot_table(index="member_id", columns="class_type", values="visits", aggfunc="sum", fill_value=0)
    wide.columns.name = None
    classes = list(wide.columns)
    wide["total"] = wide[classes].sum(axis=1)
    wide["favourite"] = wide[classes].idxmax(axis=1)
    scores = member_survey.melt(id_vars="member_id", value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], value_name="score").groupby("member_id")["score"].mean()
    wide["avg_score"] = wide.index.map(scores).astype(float).round(2)
    return wide.reset_index().sort_values("member_id")
```

## Lỗi thường gặp

- Tính câu hỏi bị bỏ qua là 0 trong trung bình
- aggfunc='count' → đếm số tuần thay vì lượt tập

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
