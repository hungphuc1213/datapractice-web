## Hướng làm

1. Mean của cột 0/1 là một xác suất.
2. P(cả hai) lấy từ tích hai cờ trên từng dòng, rồi lấy mean.
3. Phần giao bị đếm hai lần trong P(thẻ) + P(ví), nên trừ đi một lần.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(payments):
    g = payments.assign(both=payments["used_card"] * payments["used_wallet"]).groupby("month")
    out = pd.DataFrame({
        "p_card": g["used_card"].mean(),
        "p_wallet": g["used_wallet"].mean(),
        "p_both": g["both"].mean(),
    })
    out["p_card_or_wallet"] = out["p_card"] + out["p_wallet"] - out["p_both"]
    return out.round(3).reset_index().sort_values("month")
```

## Lỗi thường gặp

- Cộng P(thẻ) và P(ví) mà không trừ phần giao
- Giả định độc lập: P(cả hai) = P(thẻ) × P(ví)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
