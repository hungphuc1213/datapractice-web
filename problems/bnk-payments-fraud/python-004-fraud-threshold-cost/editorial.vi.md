## Hướng làm

1. Tạo hai Series boolean: cảnh báo và gian lận.
2. Precision chia cho số cảnh báo, recall chia cho mọi gian lận.
3. Quy cả hai loại sai sót ra tiền: gian lận bị lọt và công kiểm tra.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(payments, settings):
    cost = settings["review_cost"].iloc[0]
    rows = []
    for t in (50, 70, 90):
        alert = payments["risk_score"] >= t
        fraud = payments["is_fraud"] == 1
        hit = (alert & fraud).sum()
        missed = payments.loc[~alert & fraud, "amount"].sum()
        rows.append({"threshold": t, "alerts": int(alert.sum()), "precision_pct": round(hit / alert.sum() * 100, 2), "recall_pct": round(hit / fraud.sum() * 100, 2),
                     "missed_fraud": int(missed), "total_cost": int(missed + cost * alert.sum())})
    return pd.DataFrame(rows).sort_values("threshold")
```

## Lỗi thường gặp

- Dùng > thay vì ≥ nên điểm đúng bằng ngưỡng bị lọt
- Đảo precision và recall
- Chỉ tính chi phí cảnh báo sai, trong khi cảnh báo nào cũng phải kiểm tra

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
