## Hướng làm

1. Với mỗi khu vực, lấy thời gian giao của khu vực đó.
2. Chuẩn hóa cam kết: z = (cam kết − trung bình) / sd.
3. Xác suất phần đuôi phải của phân phối chuẩn tắc là 0.5 × erfc(z / √2); `math.erfc` có sẵn trong thư viện chuẩn.
4. So ước lượng với tỷ lệ thực tế: z ≈ 1 → khoảng 16% trễ, z ≈ 2 → khoảng 2.5% (quy tắc 68-95-99.7).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


import math


def solve(deliveries, sla):
    rows = []
    for _, r in sla.iterrows():
        s = deliveries.loc[deliveries["zone"] == r["zone"], "minutes"]
        mean, sd = s.mean(), s.std(ddof=1)
        z = (r["promise_min"] - mean) / sd
        rows.append({"zone": r["zone"], "mean_min": round(mean, 2), "sd_min": round(sd, 2), "z": round(z, 2),
                     "est_late_pct": round(50 * math.erfc(z / math.sqrt(2)), 2),
                     "actual_late_pct": round((s > r["promise_min"]).mean() * 100, 2)})
    return pd.DataFrame(rows).sort_values("zone")
```

## Lỗi thường gặp

- Trả về P(X < cam kết), tức tỷ lệ đúng hạn, thay vì tỷ lệ trễ
- Dùng độ lệch chuẩn tổng thể (`ddof=0`, mặc định của NumPy)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
