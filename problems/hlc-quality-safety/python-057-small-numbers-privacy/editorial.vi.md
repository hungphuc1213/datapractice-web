## Hướng làm

1. `nunique` đếm bệnh nhân thay vì lượt khám.
2. Đếm số ô nhỏ của từng phường.
3. Sắp xếp các ô còn lại rồi che ô đầu tiên.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(visits):
    n = visits.groupby(["district", "diagnosis"])["patient_id"].nunique().reset_index(name="n")
    n["shown"] = np.where(n["n"] < 5, "<5", n["n"].astype(str))
    small = (n["n"] < 5).groupby(n["district"]).sum()
    for district in small[small == 1].index:
        rest = n[(n["district"] == district) & (n["n"] >= 5)].sort_values(["n", "diagnosis"])
        if len(rest):
            n.loc[rest.index[0], "shown"] = "hidden"
    n["district_total"] = n.groupby("district")["n"].transform("sum")
    return n[["district", "diagnosis", "shown", "district_total"]].sort_values(["district", "diagnosis"])
```

## Lỗi thường gặp

- Chỉ che ô nhỏ: lấy tổng trừ các ô khác là ra
- Đếm lượt khám nên hai bệnh nhân khám ba lần trông như sáu người

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
