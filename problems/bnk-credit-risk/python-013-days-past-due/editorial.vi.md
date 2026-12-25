## Hướng làm

1. So số phải trả cộng dồn với tổng đã trả: kỳ được bù đủ khi `cum_due <= paid`.
2. Kỳ đầu tiên chưa được bù cho ngày hạn để bắt đầu đếm.
3. `reindex` và `fillna(0)` giữ các khoản vay đang trả đúng hạn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(schedule, payments):
    today = pd.Timestamp("2026-06-30")
    s = schedule.sort_values(["loan_id", "instalment_no"]).copy()
    s["cum_due"] = s.groupby("loan_id")["amount_due"].cumsum()
    paid = payments.groupby("loan_id")["amount"].sum()
    s["paid"] = s["loan_id"].map(paid).fillna(0)
    late = s[s["cum_due"] > s["paid"]]
    oldest = late.groupby("loan_id")["due_date"].min()
    g = s.groupby("loan_id").agg(due=("amount_due", "sum"), paid_amount=("paid", "first"))
    out = pd.DataFrame({"overdue_amount": (g["due"] - g["paid_amount"]).clip(lower=0).astype("int64")})
    out["dpd"] = (today - oldest).dt.days.reindex(out.index).fillna(0).astype(int)
    out["risk_group"] = np.select([out["dpd"] == 0, out["dpd"] <= 30, out["dpd"] <= 90], ["current", "1-30", "31-90"], "90+")
    return out.reset_index().sort_values(["dpd", "loan_id"], ascending=[False, True])
```

## Lỗi thường gặp

- Đếm từ kỳ chưa trả mới nhất nên khoản vay nào cũng trông tốt hơn
- So tổng đã trả với từng kỳ riêng lẻ
- Coi kỳ mới trả một phần là đã trả đủ

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
