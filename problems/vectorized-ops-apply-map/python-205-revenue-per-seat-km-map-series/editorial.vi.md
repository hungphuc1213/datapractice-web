## Hướng làm

1. `routes.set_index("route_code")["distance_km"]` là một Series hoạt động như bảng tra cứu.
2. `flights["route_code"].map(series_đó)` trả về quãng đường của mỗi chuyến, khớp với từng dòng flights.
3. Sau đó tính RASK bằng phép tính vector hóa và làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights, routes):
    dist = routes.set_index("route_code")["distance_km"]
    out = flights[["flight_id", "route_code"]].copy()
    out["distance_km"] = flights["route_code"].map(dist)
    out["rask_cents"] = (flights["revenue_usd"] * 100 / (flights["seats"] * out["distance_km"])).round(2)
    return out
```

## Lỗi thường gặp

- Chia cho hành khách thay vì số ghế (đó là yield, không phải RASK)
- Quên * 100 → ra đô la, phần lớn thành 0.0 sau khi làm tròn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
