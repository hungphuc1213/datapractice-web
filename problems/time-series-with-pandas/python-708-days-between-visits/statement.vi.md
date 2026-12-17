# Số ngày giữa hai lần sạc

> Chủ đề: **Ngày giờ & chuỗi thời gian** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Bộ phận giữ chân khách xem các xe chờ bao lâu giữa các lần sạc.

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

- Với mỗi phiên, `prev_start` = `start_time` trước đó của cùng xe (`groupby(...).shift(1)` sau khi sắp theo xe và thời gian).
- `hours_since_prev` = số giờ giữa `prev_start` và `start_time`, làm tròn **1 chữ số thập phân**; thiếu ở phiên đầu tiên của mỗi xe.
- Trả về `session_id`, `vehicle_id`, `hours_since_prev`, sắp theo `vehicle_id`, rồi `start_time`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `session_id` | Phiên |
| 2 | `vehicle_id` | Xe |
| 3 | `hours_since_prev` | Số giờ kể từ phiên trước của xe |

**Sắp xếp:** `vehicle_id`, rồi `start_time`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (34/34 dòng)

| session_id | vehicle_id | hours_since_prev |
|---|---|---|
| 4 | 29E-576.68 | NaN |
| 14 | 29E-576.68 | 96.4 |
| 3 | 29E-814.79 | NaN |
| 19 | 29E-814.79 | 118.4 |
| 29 | 29E-814.79 | 61.8 |
| 9 | 29E-872.21 | NaN |
| 26 | 29E-872.21 | 103.8 |
| 2 | 30H-511.68 | NaN |
| 5 | 30H-511.68 | 26 |
| 8 | 30H-511.68 | 28.2 |
| 10 | 30H-511.68 | 19.5 |
| 12 | 30H-511.68 | 35.2 |
| 16 | 30H-511.68 | 11.8 |
| 33 | 30H-511.68 | 96 |
| 6 | 43A-349.34 | NaN |
| 7 | 43A-349.34 | 12 |
| 24 | 43A-349.34 | 118.3 |
| 32 | 43A-349.34 | 49 |
| 13 | 43A-484.93 | NaN |
| 18 | 43A-484.93 | 12 |
| 23 | 43A-484.93 | 22.5 |
| 28 | 43A-484.93 | 41 |
| 1 | 43A-495.81 | NaN |
| 11 | 43A-495.81 | 80.8 |
| 21 | 43A-495.81 | 60.5 |
| 30 | 43A-495.81 | 51.5 |
| 15 | 43A-919.72 | NaN |
| 17 | 43A-919.72 | 5.6 |
| 22 | 43A-919.72 | 23.4 |
| 20 | 51K-704.32 | NaN |
| 25 | 51K-704.32 | 37.4 |
| 27 | 51K-704.32 | 1.8 |
| 31 | 51K-704.32 | 25.8 |
| 34 | 51K-919.97 | NaN |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
