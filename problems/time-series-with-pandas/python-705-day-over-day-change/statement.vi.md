# Biến động so với ngày trước (shift, diff, pct_change)

> Chủ đề: **Ngày giờ & chuỗi thời gian** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Báo cáo ngày so sánh doanh thu mỗi ngày với ngày trước đó.

Bài này chỉ dùng bảng `charging_sessions`.

## Dữ liệu

**`charging_sessions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `session_id` | int | Mã phiên sạc (duy nhất) |
| `station_id` | int | Trạm sạc (`stations.station_id`) |
| `vehicle_id` | str | Biển số xe, ví dụ `'51K-123.45'` |
| `start_time` | datetime64 | Thời điểm cắm sạc |
| `end_time` | datetime64 | Thời điểm rút sạc (luôn sau `start_time`, có thể sang ngày hôm sau) |
| `energy_kwh` | float | Điện năng đã sạc (kWh) |
| `cost_usd` | float | Số tiền đã trả (USD) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(charging_sessions):
    ...
```

## Yêu cầu

- Doanh thu ngày = tổng `cost_usd` theo ngày của `start_time`, **chỉ các ngày có phiên** (không resample).
- `prev_revenue` = doanh thu của dòng trước (`shift(1)`), `change` = chênh lệch (`diff()`), `change_pct` = `pct_change() * 100`.
- Làm tròn các giá trị tiền **2 chữ số thập phân** và `change_pct` **1 chữ số thập phân**; ngày đầu có giá trị thiếu.
- Trả về `date` (`'YYYY-MM-DD'`), `revenue`, `prev_revenue`, `change`, `change_pct`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `date` | 'YYYY-MM-DD' |
| 2 | `revenue` | Doanh thu trong ngày |
| 3 | `prev_revenue` | Ngày có phiên trước đó |
| 4 | `change` | Chênh lệch |
| 5 | `change_pct` | Thay đổi (%) |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| date | revenue | prev_revenue | change | change_pct |
|---|---|---|---|---|
| 2026-07-01 | 19.83 | NaN | NaN | NaN |
| 2026-07-02 | 27.16 | 19.83 | 7.33 | 37 |
| 2026-07-03 | 24.9 | 27.16 | -2.26 | -8.3 |
| 2026-07-04 | 24.96 | 24.9 | 0.06 | 0.2 |
| 2026-07-06 | 69.87 | 24.96 | 44.91 | 179.9 |
| 2026-07-07 | 46.12 | 69.87 | -23.75 | -34 |
| 2026-07-08 | 49.67 | 46.12 | 3.55 | 7.7 |
| 2026-07-09 | 20.56 | 49.67 | -29.11 | -58.6 |
| 2026-07-10 | 16.56 | 20.56 | -4 | -19.5 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
