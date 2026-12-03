## Hướng làm

1. `margins=True` thêm một dòng và một cột chứa tổng theo cùng `aggfunc`.
2. `margins_name` đặt nhãn cho chúng.
3. Ép sang int, xóa tên columns và reset index.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum",
                                       fill_value=0, margins=True, margins_name="Total").astype(int)
    out.columns.name = None
    return out.reset_index()
```

## Lỗi thường gặp

- Chỉ thêm cột Total, không có dòng Total
- Tên mặc định 'All' thay vì 'Total'

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
