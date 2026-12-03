## Hướng làm

1. `pivot_table` vừa nhóm vừa trải ra trong một lần gọi: `index` cho các dòng, `columns` cho các cột mới, `values` + `aggfunc` điền các ô.
2. `fill_value=0` thay các tổ hợp trống.
3. `reset_index()` đưa `gym` về thành cột; xóa `columns.name` để bỏ nhãn `class_type` còn sót trên tiêu đề.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum", fill_value=0)
    out.columns.name = None
    return out.reset_index()
```

## Lỗi thường gặp

- aggfunc='count' → đếm số dòng tuần thay vì cộng lượt tập
- aggfunc mặc định là mean → ra lượt trung bình mỗi dòng, không phải tổng
- Không có fill_value → ô trống là NaN thay vì 0

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
