## Hướng làm

1. Sắp đơn theo khách, ngày và mã.
2. `groupby(...).nth(1)` trả về dòng thứ hai của mỗi khách (khách chỉ có một đơn sẽ không có); `first()` cho ngày đầu tiên.
3. Tính khoảng cách theo ngày và chia nhóm bằng `np.select`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    o = orders.sort_values(["customer_id", "order_date", "order_id"])
    first = o.groupby("customer_id")["order_date"].nth(0)
    second = o.groupby("customer_id")["order_date"].nth(1)
    out = pd.DataFrame({"customer_id": o.loc[second.index, "customer_id"].values, "second": second.values})
    out["first"] = out["customer_id"].map(o.groupby("customer_id")["order_date"].first())
    out["days_to_second"] = (out["second"] - out["first"]).dt.days
    out["bucket"] = np.select([out["days_to_second"] <= 14, out["days_to_second"] <= 30], ["0-14", "15-30"], default="31+")
    out["first_order"] = out["first"].dt.strftime("%Y-%m-%d")
    out["second_order"] = out["second"].dt.strftime("%Y-%m-%d")
    return out.sort_values("customer_id")[["customer_id", "first_order", "second_order", "days_to_second", "bucket"]]
```

## Lỗi thường gặp

- Dùng đơn cuối thay vì đơn thứ hai
- Dùng < thay vì <= cho biên nhóm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
