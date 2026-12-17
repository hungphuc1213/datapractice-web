# Điện năng lũy kế của từng xe

> Chủ đề: **Ngày giờ & chuỗi thời gian** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Chương trình khách hàng thân thiết thưởng cho xe theo điện năng cộng dồn.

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

- Sắp phiên theo `vehicle_id`, rồi `start_time`.
- `visit_no` = 1 cho phiên đầu của xe, 2 cho phiên thứ hai…; `cumulative_kwh` = tổng cộng dồn `energy_kwh` của xe (2 chữ số thập phân).
- Trả về `session_id`, `vehicle_id`, `visit_no`, `cumulative_kwh`, theo thứ tự đó.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `session_id` | Phiên |
| 2 | `vehicle_id` | Xe |
| 3 | `visit_no` | 1, 2, 3… theo xe |
| 4 | `cumulative_kwh` | Điện năng cộng dồn |

**Sắp xếp:** `vehicle_id`, rồi `start_time`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (34/34 dòng)

| session_id | vehicle_id | visit_no | cumulative_kwh |
|---|---|---|---|
| 4 | 29E-576.68 | 1 | 18.55 |
| 14 | 29E-576.68 | 2 | 29.87 |
| 3 | 29E-814.79 | 1 | 30.57 |
| 19 | 29E-814.79 | 2 | 61.29 |
| 29 | 29E-814.79 | 3 | 90.65 |
| 9 | 29E-872.21 | 1 | 64.84 |
| 26 | 29E-872.21 | 2 | 96.9 |
| 2 | 30H-511.68 | 1 | 16.07 |
| 5 | 30H-511.68 | 2 | 115.8 |
| 8 | 30H-511.68 | 3 | 207.49 |
| 10 | 30H-511.68 | 4 | 251.16 |
| 12 | 30H-511.68 | 5 | 269.31 |
| 16 | 30H-511.68 | 6 | 324.93 |
| 33 | 30H-511.68 | 7 | 351.58 |
| 6 | 43A-349.34 | 1 | 23.3 |
| 7 | 43A-349.34 | 2 | 44.79 |
| 24 | 43A-349.34 | 3 | 110.66 |
| 32 | 43A-349.34 | 4 | 145.04 |
| 13 | 43A-484.93 | 1 | 61.99 |
| 18 | 43A-484.93 | 2 | 104.49 |
| 23 | 43A-484.93 | 3 | 161.68 |
| 28 | 43A-484.93 | 4 | 213.3 |
| 1 | 43A-495.81 | 1 | 52.01 |
| 11 | 43A-495.81 | 2 | 64.9 |
| 21 | 43A-495.81 | 3 | 91.84 |
| 30 | 43A-495.81 | 4 | 104.29 |
| 15 | 43A-919.72 | 1 | 95.64 |
| 17 | 43A-919.72 | 2 | 118.91 |
| 22 | 43A-919.72 | 3 | 198.57 |
| 20 | 51K-704.32 | 1 | 63.19 |
| 25 | 51K-704.32 | 2 | 148.56 |
| 27 | 51K-704.32 | 3 | 191.06 |
| 31 | 51K-704.32 | 4 | 204.34 |
| 34 | 51K-919.97 | 1 | 16.68 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
