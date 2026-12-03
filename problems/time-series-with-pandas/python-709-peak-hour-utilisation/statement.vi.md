# Tỉ trọng giờ cao điểm theo trạm

> Chủ đề: **Xử lý ngày tháng & chuỗi thời gian** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Giờ cao điểm là 17:00-20:59 (giờ bắt đầu từ 17 đến 20, tính cả hai đầu). Bộ phận giá muốn tỉ trọng phiên của mỗi trạm bắt đầu trong giờ cao điểm.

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

**`stations`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `station_id` | int | Mã trạm (duy nhất) |
| `city` | str | Thành phố |
| `opened_date` | datetime64 | Ngày khai trương |
| `num_ports` | int | Số cổng sạc |
| `operator` | str | Đơn vị vận hành |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(charging_sessions, stations):
    ...
```

## Yêu cầu

- `is_peak` = giờ bắt đầu từ 17 đến 20, tính cả hai đầu.
- Theo trạm: `sessions`, `peak_sessions`, `peak_share_pct` (1 chữ số thập phân). Mọi trạm trong `stations` đều xuất hiện (0 và 0.0 khi không có phiên).
- Trả về `station_id`, `city`, `sessions`, `peak_sessions`, `peak_share_pct`, sắp theo `peak_share_pct` từ cao xuống thấp, rồi `station_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station_id` | Trạm |
| 2 | `city` | Thành phố |
| 3 | `sessions` | Số phiên |
| 4 | `peak_sessions` | Phiên bắt đầu 17-20h |
| 5 | `peak_share_pct` | Tỉ trọng cao điểm % |

**Sắp xếp:** `peak_share_pct` giảm dần, rồi `station_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| station_id | city | sessions | peak_sessions | peak_share_pct |
|---|---|---|---|---|
| 1 | Ho Chi Minh City | 12 | 6 | 50 |
| 2 | Hanoi | 12 | 6 | 50 |
| 3 | Da Nang | 10 | 2 | 20 |
| 4 | Ho Chi Minh City | 0 | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
