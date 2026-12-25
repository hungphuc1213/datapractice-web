## Hướng làm

1. Sắp xếp theo `sample_no` trước.
2. Một chuỗi mới bắt đầu khi đổi phía: `(side != side.shift()).cumsum()`.
3. `cumcount() + 1` đếm trong từng chuỗi.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(samples):
    d = samples.sort_values("sample_no").copy()
    ref = d.loc[d["sample_no"] <= 20, "length_mm"]
    mean, sd = ref.mean(), ref.std(ddof=1)
    d["low"], d["high"] = round(mean - 3 * sd, 3), round(mean + 3 * sd, 3)
    out = (d["length_mm"] - mean).abs() > 3 * sd
    side = np.sign(d["length_mm"] - mean)
    run = side.groupby((side != side.shift()).cumsum()).cumcount() + 1
    d["run_length"] = run
    d["signal"] = np.select([out, (run >= 8) & (side != 0)], ["outside limits", "shift"], "")
    return d[(d["signal"] != "") & (d["sample_no"] > 20)][["sample_no", "length_mm", "low", "high", "run_length", "signal"]]
```

## Lỗi thường gặp

- Tính giới hạn gồm cả mẫu xấu nên giới hạn giãn ra và che mất vấn đề
- Chỉ tìm ngoại lai, bỏ sót sự dịch chuyển từ từ

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
