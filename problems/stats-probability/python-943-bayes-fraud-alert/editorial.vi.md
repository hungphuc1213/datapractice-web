## Hướng làm

1. P(cảnh báo) cộng cảnh báo đúng (gian lận và bị bắt) với cảnh báo sai (không gian lận nhưng bị bắt).
2. Bayes: P(gian lận | cảnh báo) = P(cảnh báo | gian lận) × P(gian lận) / P(cảnh báo).
3. Với sự kiện hiếm, phần lớn cảnh báo là sai kể cả khi mô hình rất nhạy: đó là hiệu ứng base rate.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(alert_models):
    df = alert_models.copy()
    p_alert = df["sensitivity"] * df["fraud_rate"] + df["false_positive_rate"] * (1 - df["fraud_rate"])
    out = pd.DataFrame({
        "model": df["model"],
        "alert_rate_pct": (p_alert * 100).round(3),
        "precision_pct": (df["sensitivity"] * df["fraud_rate"] / p_alert * 100).round(2),
        "alerts_per_10k": (p_alert * 10000).round(1),
    })
    return out.sort_values(["precision_pct", "model"], ascending=[False, True])
```

## Lỗi thường gặp

- Báo cáo sensitivity như là precision (bỏ qua base rate)
- P(cảnh báo) dùng false_positive_rate × fraud_rate thay vì × (1 − fraud_rate)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
