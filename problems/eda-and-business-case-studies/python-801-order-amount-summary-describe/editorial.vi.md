## Hướng làm

1. `Series.describe()` trả về count, mean, std, min, 25%, 50%, 75% và max trong một Series.
2. Đổi tên nhãn phân vị, chọn theo thứ tự yêu cầu và làm tròn.
3. `rename_axis("stat").reset_index(name="value")` biến Series thành bảng hai cột.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders["amount_usd"].describe()
    d = d.rename({"25%": "p25", "50%": "median", "75%": "p75"})
    out = d[["count", "mean", "std", "min", "p25", "median", "p75", "max"]].round(2)
    return out.rename_axis("stat").reset_index(name="value")
```

## Lỗi thường gặp

- Dùng độ lệch chuẩn tổng thể (ddof=0) thay vì độ lệch chuẩn mẫu
- Báo cáo trung bình như trung vị

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
