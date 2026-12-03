## Hướng làm

1. Lọc các chuyến đã khai thác, rồi `map` khu vực từ một Series có index là `route_code`.
2. Viết ba điều kiện thành các Series boolean theo thứ tự ưu tiên và đưa vào `np.select` với `default=""`.
3. Giữ các dòng có cờ khác rỗng và sắp theo `flag`, rồi `flight_id`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights, routes):
    op = flights[flights["passengers"] > 0].copy()
    op["region"] = op["route_code"].map(routes.set_index("route_code")["region"])
    lf = op["passengers"] / op["seats"] * 100
    conditions = [op["delay_min"] > 120,
                  (op["region"] == "International") & (lf < 60),
                  (op["region"] == "Domestic") & (lf < 50)]
    op["flag"] = np.select(conditions, ["Long delay", "Empty international", "Empty domestic"], default="")
    op["load_factor_pct"] = lf.round(1)
    out = op[op["flag"] != ""].sort_values(["flag", "flight_id"])
    return out[["flight_id", "route_code", "region", "load_factor_pct", "delay_min", "flag"]]
```

## Lỗi thường gặp

- Kiểm tra quy tắc lấp đầy trước quy tắc trễ → chuyến vắng và trễ lâu bị gắn sai cờ
- Dùng ngưỡng 60% cho cả chuyến nội địa

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
