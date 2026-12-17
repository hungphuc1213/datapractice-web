# Thời lượng phiên sạc và giờ bắt đầu

> Chủ đề: **Ngày giờ & chuỗi thời gian** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Bộ phận vận hành muốn biết thời lượng của mỗi phiên sạc và thời điểm bắt đầu.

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

- `duration_min` = số phút giữa `start_time` và `end_time` (số nguyên; phiên có thể qua nửa đêm).
- `start_hour` = giờ của `start_time` (0-23); `weekday` = tên thứ của `start_time` bằng tiếng Anh (ví dụ `'Monday'`).
- Trả về `session_id`, `duration_min`, `start_hour`, `weekday`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `session_id` | Phiên sạc |
| 2 | `duration_min` | Thời lượng (phút) |
| 3 | `start_hour` | Giờ bắt đầu 0-23 |
| 4 | `weekday` | Tên thứ |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (34/34 dòng)

| session_id | duration_min | start_hour | weekday |
|---|---|---|---|
| 1 | 120 | 11 | Wednesday |
| 2 | 60 | 17 | Wednesday |
| 3 | 75 | 23 | Wednesday |
| 4 | 35 | 11 | Thursday |
| 5 | 150 | 19 | Thursday |
| 6 | 35 | 20 | Thursday |
| 7 | 35 | 8 | Friday |
| 8 | 150 | 23 | Friday |
| 9 | 120 | 11 | Saturday |
| 10 | 90 | 18 | Saturday |
| 11 | 45 | 20 | Saturday |
| 12 | 35 | 6 | Monday |
| 13 | 150 | 7 | Monday |
| 14 | 35 | 11 | Monday |
| 15 | 150 | 12 | Monday |
| 16 | 90 | 18 | Monday |
| 17 | 60 | 18 | Monday |
| 18 | 120 | 19 | Monday |
| 19 | 60 | 21 | Monday |
| 20 | 90 | 6 | Tuesday |
| 21 | 75 | 8 | Tuesday |
| 22 | 150 | 17 | Tuesday |
| 23 | 90 | 18 | Tuesday |
| 24 | 90 | 7 | Wednesday |
| 25 | 150 | 19 | Wednesday |
| 26 | 75 | 19 | Wednesday |
| 27 | 90 | 21 | Wednesday |
| 28 | 75 | 11 | Thursday |
| 29 | 45 | 11 | Thursday |
| 30 | 45 | 12 | Thursday |
| 31 | 35 | 23 | Thursday |
| 32 | 120 | 8 | Friday |
| 33 | 75 | 18 | Friday |
| 34 | 35 | 18 | Friday |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
