## Hướng làm

1. `Series.map(dict)` tra từng giá trị trong dictionary.
2. Giá trị không phải khóa của dictionary sẽ thành NaN.
3. `fillna("Other")` thay các NaN đó.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights):
    makers = {"A320": "Airbus", "A321": "Airbus", "B737": "Boeing", "B787": "Boeing", "ATR72": "ATR", "E190": "Embraer"}
    out = flights[["flight_id", "aircraft"]].copy()
    out["manufacturer"] = flights["aircraft"].map(makers).fillna("Other")
    return out
```

## Lỗi thường gặp

- map không có fillna → mã lạ thành NaN thay vì 'Other'
- Dùng replace → mã lạ giữ nguyên mã thay vì 'Other'

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
