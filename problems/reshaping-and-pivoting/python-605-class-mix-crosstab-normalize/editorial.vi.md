## Hướng làm

1. `pd.crosstab(a, b)` đếm các tổ hợp; với `values=` và `aggfunc="sum"` nó cộng một cột thay vì đếm.
2. `normalize="index"` chia mỗi dòng cho tổng dòng, `"columns"` chia mỗi cột, `"all"` chia tổng chung.
3. Nhân 100, làm tròn và reset index.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    ct = pd.crosstab(class_attendance["gym"], class_attendance["class_type"], values=class_attendance["visits"],
                     aggfunc="sum", normalize="index").fillna(0)
    ct = (ct * 100).round(1)
    ct.columns.name = None
    return ct.reset_index().sort_values("gym")
```

## Lỗi thường gặp

- normalize='columns' → tỉ trọng lượt của mỗi lớp theo chi nhánh (cột cộng lại 100)
- Không có values/aggfunc → tỉ trọng theo số dòng, không theo lượt tập

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
