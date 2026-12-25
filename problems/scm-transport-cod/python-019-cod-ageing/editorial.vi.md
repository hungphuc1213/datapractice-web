## Hướng làm

1. Cộng các lần chuyển theo kiện trước khi merge.
2. Số ngày quá hạn = tuổi − 7.
3. Kiểm tra: ba nhóm cộng lại bằng `open_amount`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(parcels, transfers):
    paid = transfers.groupby("parcel_id", as_index=False)["amount"].sum()
    d = parcels.merge(paid, on="parcel_id", how="left")
    d["open"] = d["cod_amount"] - d["amount"].fillna(0)
    late = (pd.Timestamp("2026-06-30") - d["delivered_date"]).dt.days - 7
    d["not_due"] = d["open"].where(late <= 0, 0)
    d["overdue_1_7"] = d["open"].where((late > 0) & (late <= 7), 0)
    d["overdue_8_plus"] = d["open"].where(late > 7, 0)
    g = d.groupby("carrier")[["open", "not_due", "overdue_1_7", "overdue_8_plus"]].sum().astype("int64")
    g["overdue_pct"] = ((g["overdue_1_7"] + g["overdue_8_plus"]) / g["open"] * 100).round(2)
    return g.rename(columns={"open": "open_amount"}).reset_index().sort_values("carrier")
```

## Lỗi thường gặp

- Merge từng lần chuyển: kiện trả làm hai lần bị tính hai lần
- Đếm từ ngày giao, quên 7 ngày theo hợp đồng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
