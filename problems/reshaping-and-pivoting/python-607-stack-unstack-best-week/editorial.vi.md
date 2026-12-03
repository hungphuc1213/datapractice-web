## Hướng làm

1. `unstack(cấp)` chuyển một cấp index thành cột (dài → rộng); `stack()` làm ngược lại (rộng → dài).
2. Trên bảng rộng `idxmax(axis=1)` trả về nhãn cột của giá trị lớn nhất mỗi dòng, `max(axis=1)` trả về giá trị.
3. Sau `stack()`, giữ giá trị > 0 và đếm theo lớp bằng `groupby(level="class_type").size()`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    s = class_attendance.groupby(["class_type", "week_start"])["visits"].sum()
    wide = s.unstack("week_start", fill_value=0)
    long = wide.stack()
    out = pd.DataFrame({
        "best_week": wide.idxmax(axis=1).dt.strftime("%Y-%m-%d"),
        "best_visits": wide.max(axis=1),
        "weeks_active": long[long > 0].groupby(level="class_type").size(),
    })
    return out.reset_index().sort_values("class_type")
```

## Lỗi thường gặp

- Báo cáo tuần gần nhất thay vì tuần có nhiều lượt nhất
- weeks_active = số cột → đếm cả tuần không có lượt

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
