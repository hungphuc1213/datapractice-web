## Hướng làm

1. Pivot: mỗi tài khoản một cột, mỗi ngày thay đổi một dòng.
2. Thêm đủ các ngày của tháng 6 vào index, sắp xếp rồi `ffill()`.
3. Cắt lấy tháng 6 **sau khi** điền, nếu không sẽ mất số dư của tháng 5.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(balance_changes):
    days = pd.date_range("2026-06-01", "2026-06-30")
    w = balance_changes.pivot(index="change_date", columns="account_id", values="balance")
    w = w.reindex(w.index.union(days)).sort_index().ffill().loc[days]
    out = pd.DataFrame({"average_balance": w.mean(), "month_end_balance": w.iloc[-1]})
    out["average_balance"] = out["average_balance"].round(0)
    out["interest"] = (out["average_balance"] * 0.024 * 30 / 365).round(0)
    out.index.name = "account_id"
    return out.reset_index().sort_values("account_id")
```

## Lỗi thường gặp

- Lấy trung bình các dòng có sẵn nên số dư giữ 20 ngày nặng bằng số dư giữ 1 ngày
- Trả lãi theo số dư cuối tháng
- Điền ngược: tiền gửi được tính trước cả ngày gửi

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
