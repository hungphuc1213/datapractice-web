## Hướng làm

1. Một pivot cho trung bình, một pivot cho số lượng.
2. Chỉ giữ cấp có cả hai giới.
3. Trọng số là số nữ, vì câu hỏi là họ bị thiệt bao nhiêu.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    avg = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="mean")
    n = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="size", fill_value=0)
    both = (n["F"] > 0) & (n["M"] > 0)
    gap = ((avg["M"] - avg["F"]) / avg["M"] * 100)[both]
    w = n["F"][both]
    men, women = e.loc[e["gender"] == "M", "salary"].mean(), e.loc[e["gender"] == "F", "salary"].mean()
    raw = (men - women) / men * 100
    adj = (gap * w).sum() / w.sum()
    return pd.DataFrame({"metric": ["Unadjusted gap", "Adjusted gap", "Explained by level"], "value_pct": [round(raw, 2), round(adj, 2), round(raw - adj, 2)]})
```

## Lỗi thường gặp

- Cho mọi cấp trọng số như nhau, kể cả cấp rất ít nữ
- Chia cho lương của nữ

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
