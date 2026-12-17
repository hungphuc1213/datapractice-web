# Số phiên mỗi ngày của từng trạm, kể cả ngày bằng 0 (reindex)

> Chủ đề: **Ngày giờ & chuỗi thời gian** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Giám sát hoạt động cần một lưới đầy đủ: mọi trạm × mọi ngày trong kỳ, với số phiên sạc (0 khi không có).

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

- Ngày: từ ngày `start_time` đầu tiên đến ngày cuối (`pd.date_range(..., freq='D')`). Trạm: mọi trạm trong `stations`, kể cả trạm không có phiên.
- `sessions` = số phiên bắt đầu trong ngày đó tại trạm đó.
- Trả về `station_id`, `date` (`'YYYY-MM-DD'`), `sessions`, sắp theo `station_id`, rồi `date`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station_id` | Trạm |
| 2 | `date` | 'YYYY-MM-DD' |
| 3 | `sessions` | Số phiên trong ngày |

**Sắp xếp:** `station_id`, rồi `date`, đều tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (40/40 dòng)

| station_id | date | sessions |
|---|---|---|
| 1 | 2026-07-01 | 0 |
| 1 | 2026-07-02 | 2 |
| 1 | 2026-07-03 | 2 |
| 1 | 2026-07-04 | 1 |
| 1 | 2026-07-05 | 0 |
| 1 | 2026-07-06 | 2 |
| 1 | 2026-07-07 | 2 |
| 1 | 2026-07-08 | 1 |
| 1 | 2026-07-09 | 2 |
| 1 | 2026-07-10 | 0 |
| 2 | 2026-07-01 | 1 |
| 2 | 2026-07-02 | 1 |
| 2 | 2026-07-03 | 0 |
| 2 | 2026-07-04 | 2 |
| 2 | 2026-07-05 | 0 |
| 2 | 2026-07-06 | 4 |
| 2 | 2026-07-07 | 2 |
| 2 | 2026-07-08 | 1 |
| 2 | 2026-07-09 | 0 |
| 2 | 2026-07-10 | 1 |
| 3 | 2026-07-01 | 2 |
| 3 | 2026-07-02 | 0 |
| 3 | 2026-07-03 | 0 |
| 3 | 2026-07-04 | 0 |
| 3 | 2026-07-05 | 0 |
| 3 | 2026-07-06 | 2 |
| 3 | 2026-07-07 | 0 |
| 3 | 2026-07-08 | 2 |
| 3 | 2026-07-09 | 2 |
| 3 | 2026-07-10 | 2 |
| 4 | 2026-07-01 | 0 |
| 4 | 2026-07-02 | 0 |
| 4 | 2026-07-03 | 0 |
| 4 | 2026-07-04 | 0 |
| 4 | 2026-07-05 | 0 |
| 4 | 2026-07-06 | 0 |
| 4 | 2026-07-07 | 0 |
| 4 | 2026-07-08 | 0 |
| 4 | 2026-07-09 | 0 |
| 4 | 2026-07-10 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
