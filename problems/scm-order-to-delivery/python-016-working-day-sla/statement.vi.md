# SLA tính theo ngày làm việc

> Chủ đề: **Từ đơn hàng đến giao hàng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Hợp đồng tính theo **ngày làm việc**: thứ Hai đến thứ Sáu, trừ ngày lễ. Quanh dịp 30/4 và 1/5, đếm theo ngày lịch sẽ phạt oan tài xế vì ngày nghỉ.

## Dữ liệu

**`shipments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `shipment_id` | int | Lô hàng |
| `service` | str | Dịch vụ |
| `pickup_date` | datetime64 | Ngày lấy hàng, luôn là ngày làm việc |
| `delivered_date` | datetime64 | Ngày giao, luôn là ngày làm việc |

**`holidays`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `holiday` | datetime64 | Ngày lễ |

**`sla`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `service` | str | Dịch vụ |
| `max_days` | int | Số ngày làm việc cho phép |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(shipments, holidays, sla):
    ...
```

## Yêu cầu

- Số ngày làm việc đã dùng = số ngày làm việc **sau** ngày lấy hàng, đến ngày giao. Lấy thứ Sáu, giao thứ Hai = 1; trong ngày = 0.
- Đúng hạn khi số ngày đã dùng **không quá** `max_days`.
- `avg_working_days` và `sla_pct` (đúng hạn / số lô × 100): 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `service` | Dịch vụ |
| 2 | `shipments` | Số lô hàng |
| 3 | `avg_working_days` | Số ngày làm việc trung bình |
| 4 | `on_time` | Đúng hạn |
| 5 | `sla_pct` | SLA (%) |

**Sắp xếp:** `service` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| service | shipments | avg_working_days | on_time | sla_pct |
|---|---|---|---|---|
| Express | 28 | 0.89 | 21 | 75 |
| Standard | 19 | 2.53 | 12 | 63.16 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
