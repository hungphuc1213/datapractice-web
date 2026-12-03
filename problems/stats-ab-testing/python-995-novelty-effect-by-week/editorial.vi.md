## Hướng làm

1. Cộng users và conversions theo tuần và biến thể rồi mới chia: ngày đông người có trọng số lớn hơn, đúng như mong muốn.
2. Uplift lớn ở tuần 1 rồi nhỏ dần là novelty effect: hãy đánh giá thí nghiệm dựa trên các tuần sau.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(daily):
    g = daily.groupby(["week", "variant"])[["users", "conversions"]].sum()
    cr = (g["conversions"] / g["users"]).unstack("variant")
    out = pd.DataFrame({
        "week": cr.index,
        "cr_a_pct": (cr["A"] * 100).round(3).values,
        "cr_b_pct": (cr["B"] * 100).round(3).values,
        "uplift_pct": ((cr["B"] / cr["A"] - 1) * 100).round(1).values,
    })
    return out.sort_values("week")
```

## Lỗi thường gặp

- Lấy trung bình tỷ lệ từng ngày thay vì gộp users và conversions
- Báo cáo chênh lệch tuyệt đối (điểm %) thay vì uplift tương đối

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
