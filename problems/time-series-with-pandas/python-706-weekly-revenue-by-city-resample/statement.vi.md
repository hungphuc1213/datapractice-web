# Doanh thu theo tuần của từng thành phố

> Chủ đề: **Xử lý ngày tháng & chuỗi thời gian** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Quản lý vùng nhận doanh thu theo tuần (tuần bắt đầu Thứ Hai) của từng thành phố.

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

- Map `city` của mỗi phiên từ `stations`.
- Tuần = Thứ Hai của tuần chứa `start_time` (`resample('W-MON', label='left', closed='left')` hoặc `dt.to_period('W-SUN').dt.start_time`).
- Theo thành phố và tuần: `revenue` = tổng `cost_usd` (2 chữ số thập phân), `sessions` = số phiên. Chỉ các tuần có phiên.
- Trả về `city`, `week_start` (`'YYYY-MM-DD'`), `sessions`, `revenue`, sắp theo `city`, rồi `week_start`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố |
| 2 | `week_start` | Thứ Hai của tuần |
| 3 | `sessions` | Số phiên |
| 4 | `revenue` | Doanh thu, 2 chữ số thập phân |

**Sắp xếp:** `city`, rồi `week_start`, đều tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| city | week_start | sessions | revenue |
|---|---|---|---|
| Da Nang | 2026-06-29 | 2 | 16.94 |
| Da Nang | 2026-07-06 | 8 | 59 |
| Hanoi | 2026-06-29 | 4 | 24.07 |
| Hanoi | 2026-07-06 | 8 | 60.33 |
| Ho Chi Minh City | 2026-06-29 | 5 | 55.84 |
| Ho Chi Minh City | 2026-07-06 | 7 | 83.45 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
