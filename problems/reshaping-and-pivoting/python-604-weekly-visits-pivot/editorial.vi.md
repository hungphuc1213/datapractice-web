## Hướng làm

1. `pivot` chỉ định hình lại: nó báo lỗi nếu một cặp (index, cột) xuất hiện hai lần, nên phải tổng hợp bằng `groupby` trước.
2. Điền 0 vào ô thiếu và ép sang int.
3. Định dạng tuần và đưa lên cột đầu (`insert(0, ...)` với `pop`).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    weekly = class_attendance.groupby(["week_start", "class_type"], as_index=False)["visits"].sum()
    wide = weekly.pivot(index="week_start", columns="class_type", values="visits").fillna(0).astype(int)
    wide.columns.name = None
    wide = wide.reset_index()
    wide.insert(0, "week", wide.pop("week_start").dt.strftime("%Y-%m-%d"))
    return wide.sort_values("week")
```

## Lỗi thường gặp

- Không fillna(0) → tuần không có lớp vẫn là NaN
- Đếm hội viên thay vì cộng lượt tập

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
