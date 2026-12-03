# Ước lượng tỷ lệ giao trễ bằng phân phối chuẩn

> Chủ đề: **Phân phối** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ZipRide**. Marketing muốn in cam kết thời gian giao cho từng khu vực và hỏi: nếu thời gian giao xấp xỉ phân phối chuẩn, bao nhiêu % đơn sẽ đến trễ hơn cam kết? Hãy so ước lượng đó với thực tế.

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn |
| `zone` | str | Khu vực giao |
| `minutes` | float | Thời gian giao (phút) |

**`sla`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `zone` | str | Khu vực giao |
| `promise_min` | int | Thời gian giao cam kết (phút) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(deliveries, sla):
    ...
```

## Yêu cầu

- Mỗi khu vực trong `sla` một dòng.
- `mean_min` và `sd_min` = trung bình và độ lệch chuẩn **mẫu** (`ddof=1`) của `minutes`, **2 chữ số**.
- `z` = (promise_min − mean) / sd, **2 chữ số**.
- `est_late_pct` = P(X > cam kết) theo phân phối chuẩn × 100 = `50 × math.erfc(z / sqrt(2))`, **2 chữ số** (từ z chưa làm tròn).
- `actual_late_pct` = % đơn có `minutes > promise_min`, **2 chữ số**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `zone` | Khu vực |
| 2 | `mean_min` | Số phút trung bình |
| 3 | `sd_min` | Độ lệch chuẩn mẫu |
| 4 | `z` | z-score của cam kết |
| 5 | `est_late_pct` | Ước lượng % đơn trễ theo phân phối chuẩn |
| 6 | `actual_late_pct` | % đơn trễ thực tế |

**Sắp xếp:** `zone` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| zone | mean_min | sd_min | z | est_late_pct | actual_late_pct |
|---|---|---|---|---|---|
| Zone A | 29.39 | 8.32 | 1.03 | 15.04 | 13.89 |
| Zone B | 37.67 | 6.43 | 1.45 | 7.34 | 9.09 |
| Zone C | 44.35 | 6.79 | 2.01 | 2.22 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
