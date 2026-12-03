## Hướng làm

1. Cộng users, conversions và refunds theo biến thể trên mọi ngày.
2. Tính hai tỷ lệ cho từng biến thể và z gộp cho tỷ lệ chuyển đổi.
3. Chỉ rollout khi chỉ số chính thắng **và** guardrail vẫn giữ được; một điều kiện là chưa đủ.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(ab_daily):
    t = ab_daily.groupby("variant")[["users", "conversions", "refunds"]].sum()
    cr = t["conversions"] / t["users"]
    refund = t["refunds"] / t["conversions"]
    pooled = t["conversions"].sum() / t["users"].sum()
    z = (cr["B"] - cr["A"]) / np.sqrt(pooled * (1 - pooled) * (1 / t.loc["A", "users"] + 1 / t.loc["B", "users"]))
    ok = z > 1.96 and refund["B"] <= 1.10 * refund["A"]
    return pd.DataFrame(
        {
            "cr_a": [round(cr["A"], 4)],
            "cr_b": [round(cr["B"], 4)],
            "z_stat": [round(z, 3)],
            "refund_rate_a": [round(refund["A"], 4)],
            "refund_rate_b": [round(refund["B"], 4)],
            "decision": ["rollout" if ok else "hold"],
        }
    )
```

## Lỗi thường gặp

- Quyết định chỉ dựa vào z-test -> rollout một biến thể làm tỷ lệ hoàn tiền tệ hơn nhiều
- Lấy trung bình tỷ lệ chuyển đổi và hoàn tiền theo ngày thay vì chia trên tổng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
