## Hướng làm

1. E[X] = Σ p(x) × x: nhân lợi nhuận của mỗi hành vi với xác suất của nó.
2. Cộng các tích theo từng chiến dịch.
3. Làm tròn và sắp giảm dần: dòng đầu là chiến dịch nên chọn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(outcomes):
    df = outcomes.assign(weighted=outcomes["probability"] * outcomes["profit"])
    out = df.groupby("campaign", as_index=False)["weighted"].sum().rename(columns={"weighted": "expected_profit"})
    out["expected_profit"] = out["expected_profit"].round(2)
    return out.sort_values("expected_profit", ascending=False)
```

## Lỗi thường gặp

- Lấy trung bình lợi nhuận các hành vi mà không nhân với xác suất
- Bỏ các hành vi có lợi nhuận âm -> chi phí voucher biến mất khỏi giá trị kỳ vọng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
