## Hướng làm

1. Tính số tiền thô cho cả cột: `(delay_min - 60) * 2`.
2. `clip(lower=0, upper=200)` giới hạn mọi giá trị vào khoảng trong một lần gọi.
3. NaN vẫn là NaN qua phép tính và clip; thay bằng `fillna(200)` ở cuối.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["voucher_usd"] = ((flights["delay_min"] - 60) * 2).clip(lower=0, upper=200).fillna(200)
    return out
```

## Lỗi thường gặp

- Chỉ chặn trên → chuyến trễ ít bị voucher âm
- Chuyến bị hủy được 0 thay vì 200
- Quên mức trần 200 USD

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
