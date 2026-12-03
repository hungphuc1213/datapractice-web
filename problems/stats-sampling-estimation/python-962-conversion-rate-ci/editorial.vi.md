## Hướng làm

1. Cộng sessions và conversions theo kênh trước rồi mới chia: đó là tỷ lệ gộp.
2. Sai số chuẩn của một tỷ lệ là √(p(1 − p) / n), trong đó n là số phiên.
3. Dựng khoảng tin cậy, làm tròn và sắp xếp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(daily_traffic):
    g = daily_traffic.groupby("channel", as_index=False)[["sessions", "conversions"]].sum()
    p = g["conversions"] / g["sessions"]
    se = np.sqrt(p * (1 - p) / g["sessions"])
    out = pd.DataFrame(
        {
            "channel": g["channel"],
            "sessions": g["sessions"],
            "conversion_rate": p.round(4),
            "ci_low": (p - 1.96 * se).round(4),
            "ci_high": (p + 1.96 * se).round(4),
        }
    )
    return out.sort_values("conversion_rate", ascending=False)
```

## Lỗi thường gặp

- Lấy trung bình tỷ lệ chuyển đổi các ngày -> ngày vắng nặng ký ngang ngày đông
- Dùng số ngày làm n trong sai số chuẩn thay vì số phiên

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
