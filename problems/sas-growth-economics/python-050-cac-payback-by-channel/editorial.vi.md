## Hướng làm

1. Tính lợi nhuận gộp mỗi tháng của một tài khoản một lần rồi dùng cho cả hai công thức.
2. Thời gian gắn bó trung bình là 1 / churn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(channels):
    d = channels.copy()
    d["cac"] = d["spend"] / d["new_customers"].where(d["new_customers"] > 0)
    profit = d["arpa"] * d["gross_margin_pct"] / 100
    d["payback_months"] = d["cac"] / profit
    d["ltv"] = profit / (d["monthly_churn_pct"] / 100)
    d["ltv_cac"] = d["ltv"] / d["cac"]
    d["advice"] = np.select([d["cac"].isna(), (d["ltv_cac"] >= 3) & (d["payback_months"] <= 12), d["ltv_cac"] < 1], ["No customers yet", "Invest more", "Stop"], "Improve first")
    d["cac"] = d["cac"].round(0)
    d["ltv"] = d["ltv"].round(0)
    d["payback_months"] = d["payback_months"].round(1)
    d["ltv_cac"] = d["ltv_cac"].round(2)
    return d[["channel", "cac", "payback_months", "ltv", "ltv_cac", "advice"]].sort_values("channel")
```

## Lỗi thường gặp

- Dùng toàn bộ doanh thu, quên chi phí hosting và hỗ trợ
- Chỉ nhìn LTV/CAC, bỏ qua thời gian tiền bị chôn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
