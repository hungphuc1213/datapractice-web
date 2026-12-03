## Hướng làm

1. Độ dốc bình phương tối thiểu = cov(x, y) / var(x); `cov` và `var` của pandas cùng chia cho n − 1 nên tỷ số chính xác.
2. Đường hồi quy đi qua điểm (mean x, mean y), từ đó suy ra hệ số chặn.
3. Trong hồi quy đơn, r² bằng bình phương hệ số Pearson.
4. Dự báo bằng hệ số chưa làm tròn, rồi mới làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(monthly, plan):
    x, y = monthly["budget"], monthly["revenue"]
    slope = x.cov(y) / x.var()
    intercept = y.mean() - slope * x.mean()
    r2 = x.corr(y) ** 2
    forecast = intercept + slope * plan["next_budget"].iloc[0]
    return pd.DataFrame(
        {
            "slope": [round(slope, 4)],
            "intercept": [round(intercept, 2)],
            "r_squared": [round(r2, 4)],
            "forecast": [round(forecast, 2)],
        }
    )
```

## Lỗi thường gặp

- Hồi quy ngân sách theo doanh thu (đổi chỗ x và y) -> độ dốc trả lời một câu hỏi khác
- Dùng hệ số tương quan r làm độ dốc -> quên nhân với sd(y) / sd(x)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
