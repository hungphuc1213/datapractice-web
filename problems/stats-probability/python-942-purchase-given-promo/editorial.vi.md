## Hướng làm

1. Gắn nhãn mỗi phiên `promo` / `no_promo` bằng `np.where`.
2. Nhóm theo nhãn: đếm số phiên, cộng cột `purchased`.
3. P(mua | nhóm) chia cho số phiên của nhóm; P(nhóm | mua) chia cho tổng số lần mua.
4. Làm tròn và sắp xếp (thứ tự chữ cái đưa `no_promo` lên trước).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(sessions):
    df = sessions.assign(group=np.where(sessions["saw_promo"] == 1, "promo", "no_promo"))
    g = df.groupby("group", as_index=False).agg(sessions=("session_id", "count"), purchases=("purchased", "sum"))
    g["p_purchase_given_group"] = (g["purchases"] / g["sessions"]).round(4)
    g["share_of_purchases"] = (g["purchases"] / g["purchases"].sum()).round(4)
    return g.sort_values("group")
```

## Lỗi thường gặp

- Đưa P(nhóm | mua) vào cột tỷ lệ mua -> nhầm P(A | B) với P(B | A)
- Chia số lần mua của mỗi nhóm cho tổng số phiên -> ra xác suất đồng thời chứ không phải có điều kiện

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
