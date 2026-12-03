## Hướng làm

1. Có thể tính trực tiếp trên cột: `flights["passengers"] / flights["seats"]` chia từng dòng, không cần vòng lặp.
2. Nhân 100 và làm tròn bằng `.round(1)`.
3. Thêm cột mới vào bản sao của các cột đã chọn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "route_code", "passengers", "seats"]].copy()
    out["load_factor_pct"] = (flights["passengers"] / flights["seats"] * 100).round(1)
    return out
```

## Lỗi thường gặp

- Quên * 100 → ra tỉ số thay vì phần trăm
- Dùng // → phần trăm bị cắt thành số nguyên
- Lấy số ghế chia hành khách (đảo ngược tỉ số)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
