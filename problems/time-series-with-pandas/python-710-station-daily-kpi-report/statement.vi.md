# Báo cáo KPI hằng ngày của trạm

> Chủ đề: **Xử lý ngày tháng & chuỗi thời gian** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **VoltCharge**, một mạng lưới trạm sạc xe điện (hư cấu) ở Việt Nam. `charging_sessions` có mỗi phiên sạc một dòng và `stations` mô tả các trạm. Trung tâm vận hành mạng muốn, với mọi trạm và mọi ngày trong kỳ, điện năng đã sạc, tổng trượt 7 ngày và cờ ngày đông nhất.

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

- Lưới: mọi trạm trong `stations` × mọi ngày từ ngày phiên đầu đến ngày phiên cuối; `energy_kwh` = điện năng của các phiên bắt đầu trong ngày đó (0 khi không có).
- `rolling_7d` = tổng điện năng của trạm trong ngày hiện tại và 6 ngày trước (`rolling(7, min_periods=1).sum()` theo từng trạm).
- `is_best_day` = `True` vào ngày trạm có điện năng cao nhất (bằng nhau lấy ngày đầu; toàn `False` với trạm chưa từng sạc).
- Làm tròn điện năng **2 chữ số thập phân**. Trả về `station_id`, `date` (`'YYYY-MM-DD'`), `energy_kwh`, `rolling_7d`, `is_best_day`, sắp theo `station_id`, rồi `date`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station_id` | Trạm |
| 2 | `date` | 'YYYY-MM-DD' |
| 3 | `energy_kwh` | Điện năng trong ngày |
| 4 | `rolling_7d` | Tổng trượt 7 ngày |
| 5 | `is_best_day` | True vào ngày tốt nhất của trạm |

**Sắp xếp:** `station_id`, rồi `date`, đều tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (40/40 dòng)

| station_id | date | energy_kwh | rolling_7d | is_best_day |
|---|---|---|---|---|
| 1 | 2026-07-01 | 0 | 0 | False |
| 1 | 2026-07-02 | 123.03 | 123.03 | False |
| 1 | 2026-07-03 | 113.18 | 236.21 | False |
| 1 | 2026-07-04 | 43.67 | 279.88 | False |
| 1 | 2026-07-05 | 0 | 279.88 | False |
| 1 | 2026-07-06 | 126.36 | 406.24 | False |
| 1 | 2026-07-07 | 136.85 | 543.09 | True |
| 1 | 2026-07-08 | 85.37 | 628.46 | False |
| 1 | 2026-07-09 | 64.07 | 569.5 | False |
| 1 | 2026-07-10 | 0 | 456.32 | False |
| 2 | 2026-07-01 | 16.07 | 16.07 | False |
| 2 | 2026-07-02 | 18.55 | 34.62 | False |
| 2 | 2026-07-03 | 0 | 34.62 | False |
| 2 | 2026-07-04 | 77.73 | 112.35 | False |
| 2 | 2026-07-05 | 0 | 112.35 | False |
| 2 | 2026-07-06 | 132.71 | 245.06 | True |
| 2 | 2026-07-07 | 90.13 | 335.19 | False |
| 2 | 2026-07-08 | 32.06 | 351.18 | False |
| 2 | 2026-07-09 | 0 | 332.63 | False |
| 2 | 2026-07-10 | 34.38 | 367.01 | False |
| 3 | 2026-07-01 | 82.58 | 82.58 | False |
| 3 | 2026-07-02 | 0 | 82.58 | False |
| 3 | 2026-07-03 | 0 | 82.58 | False |
| 3 | 2026-07-04 | 0 | 82.58 | False |
| 3 | 2026-07-05 | 0 | 82.58 | False |
| 3 | 2026-07-06 | 80.14 | 162.72 | False |
| 3 | 2026-07-07 | 0 | 162.72 | False |
| 3 | 2026-07-08 | 108.37 | 188.51 | True |
| 3 | 2026-07-09 | 42.64 | 231.15 | False |
| 3 | 2026-07-10 | 43.33 | 274.48 | False |
| 4 | 2026-07-01 | 0 | 0 | False |
| 4 | 2026-07-02 | 0 | 0 | False |
| 4 | 2026-07-03 | 0 | 0 | False |
| 4 | 2026-07-04 | 0 | 0 | False |
| 4 | 2026-07-05 | 0 | 0 | False |
| 4 | 2026-07-06 | 0 | 0 | False |
| 4 | 2026-07-07 | 0 | 0 | False |
| 4 | 2026-07-08 | 0 | 0 | False |
| 4 | 2026-07-09 | 0 | 0 | False |
| 4 | 2026-07-10 | 0 | 0 | False |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
