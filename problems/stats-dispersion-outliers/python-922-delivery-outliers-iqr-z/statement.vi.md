# Gắn cờ outlier thời gian giao bằng IQR và z-score

> Chủ đề: **Độ phân tán & outlier** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**GoFood** (hư cấu) muốn xem lại các đơn giao bất thường trước buổi họp vận hành tuần. Hãy gắn cờ mọi đơn là outlier theo quy tắc IQR, theo z-score, hoặc cả hai.

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn (duy nhất) |
| `minutes` | float | Thời gian giao (phút) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(deliveries):
    ...
```

## Yêu cầu

- Quy tắc IQR: Q1 và Q3 bằng `quantile` của pandas (nội suy tuyến tính mặc định); outlier nằm dưới Q1 − 1.5 × IQR hoặc trên Q3 + 1.5 × IQR.
- Quy tắc z-score: z = (minutes − mean) / sd mẫu (n − 1); outlier có |z| > 2.5. Mean và sd tính trên mọi đơn.
- Chỉ trả về các đơn bị gắn cờ bởi **ít nhất một** quy tắc, `iqr_flag` và `z_flag` là 1 / 0, sắp theo `order_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `minutes` | Số phút giao |
| 3 | `iqr_flag` | 1 nếu nằm ngoài hàng rào IQR, ngược lại 0 |
| 4 | `z_flag` | 1 nếu |z| > 2.5, ngược lại 0 |

**Sắp xếp:** `order_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| order_id | minutes | iqr_flag | z_flag |
|---|---|---|---|
| 5001 | 57.6 | 1 | 0 |
| 5011 | 60.7 | 1 | 1 |
| 5024 | 8.5 | 1 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
