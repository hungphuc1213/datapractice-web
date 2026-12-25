## Hướng làm

1. Sắp xếp theo thẻ, điểm bán, số tiền và thời gian.
2. `groupby(…)['minute'].diff()` cho khoảng cách với giao dịch trước trong nhóm.
3. Bắt đầu từ mọi điểm bán, join số lần trừ đôi rồi điền 0.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(payments):
    p = payments[payments["status"] == "success"].sort_values(["card_id", "merchant", "amount", "minute", "payment_id"])
    gap = p.groupby(["card_id", "merchant", "amount"])["minute"].diff()
    d = p[gap <= 5]
    g = d.groupby("merchant").agg(double_charges=("payment_id", "count"), amount_to_refund=("amount", "sum"))
    n = payments[payments["status"] == "success"].groupby("merchant")["payment_id"].count().rename("successful_payments")
    out = n.to_frame().join(g).fillna(0).astype("int64").reset_index()
    out["double_rate_pct"] = (out["double_charges"] / out["successful_payments"] * 100).round(2)
    return out.sort_values("merchant")
```

## Lỗi thường gặp

- Giữ giao dịch thất bại nên lần thử lại bình thường trông như trừ đôi
- Dùng < 5 nên bỏ sót giao dịch cách đúng 5 phút
- Coi mọi lần mua lặp lại là trừ đôi

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
