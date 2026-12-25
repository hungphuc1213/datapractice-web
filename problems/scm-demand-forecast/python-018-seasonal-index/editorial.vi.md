## Hướng làm

1. `transform('mean')` đưa trung bình của nhóm về từng dòng.
2. Lấy trung bình các tỷ số theo quý.
3. Kiểm tra: bốn chỉ số cộng lại bằng 4.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(sales, plan_2026):
    d = sales.copy()
    d["ratio"] = d["units"] / d.groupby(["product", "year"])["units"].transform("mean")
    idx = d.groupby(["product", "quarter"])["ratio"].mean().reset_index(name="index")
    out = idx.merge(plan_2026, on="product")
    out["plan_units"] = (out["annual_units"] / 4 * out["index"]).round(0)
    out["seasonal_index"] = out["index"].round(3)
    return out[["product", "quarter", "seasonal_index", "plan_units"]].sort_values(["product", "quarter"])
```

## Lỗi thường gặp

- Dùng chung một trung bình cho hai năm nên năm lớn hơn quyết định mùa vụ
- Nhân chỉ số với kế hoạch cả năm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
