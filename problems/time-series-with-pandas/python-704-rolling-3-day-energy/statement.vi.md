# Trung bình trượt 3 ngày của điện năng

> Chủ đề: **Ngày giờ & chuỗi thời gian** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Số liệu ngày bị nhiễu. Dashboard hiển thị trung bình trượt 3 ngày của điện năng hằng ngày.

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

- Điện năng hằng ngày như bài resample (ngày không có phiên = 0).
- `rolling_3d` = trung bình của ngày hiện tại và 2 ngày trước (`rolling(3).mean()`); thiếu ở 2 ngày đầu. Làm tròn cả hai **2 chữ số thập phân**.
- Trả về `date` (`'YYYY-MM-DD'`), `energy_kwh`, `rolling_3d`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `date` | 'YYYY-MM-DD' |
| 2 | `energy_kwh` | Điện năng trong ngày |
| 3 | `rolling_3d` | Trung bình trượt 3 ngày (NaN ở 2 ngày đầu) |

**Sắp xếp:** `date` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| date | energy_kwh | rolling_3d |
|---|---|---|
| 2026-07-01 | 98.65 | NaN |
| 2026-07-02 | 141.58 | NaN |
| 2026-07-03 | 113.18 | 117.8 |
| 2026-07-04 | 121.4 | 125.39 |
| 2026-07-05 | 0 | 78.19 |
| 2026-07-06 | 339.21 | 153.54 |
| 2026-07-07 | 226.98 | 188.73 |
| 2026-07-08 | 225.8 | 264 |
| 2026-07-09 | 106.71 | 186.5 |
| 2026-07-10 | 77.71 | 136.74 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
