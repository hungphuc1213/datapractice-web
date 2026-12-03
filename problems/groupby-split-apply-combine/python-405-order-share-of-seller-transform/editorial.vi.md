## Hướng làm

1. `groupby(...).transform("sum")` trả về một Series **dài bằng bảng gốc**, mỗi dòng mang tổng của nhóm mình.
2. Đó là khác biệt với `agg`, vốn trả về mỗi nhóm một dòng: với transform bạn có thể chia trực tiếp theo từng dòng.
3. Lọc trước, rồi transform, rồi làm tròn giá trị hiển thị.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    total = d.groupby("seller_id")["gross_amount"].transform("sum")
    d["seller_total"] = total.round(2)
    d["share_pct"] = (d["gross_amount"] / total * 100).round(1)
    return d[["order_id", "seller_id", "gross_amount", "seller_total", "share_pct"]]
```

## Lỗi thường gặp

- Dùng tổng của cả sàn thay vì tổng của người bán
- Tính tổng trước khi lọc → đơn hủy và hoàn làm phình tổng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
