# Hàng đợi dài ra thế nào trong buổi sáng

> Chủ đề: **Lịch hẹn và thời gian chờ** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Tính cả ngày thì phòng khám ngoại trú đủ bác sĩ. Vậy mà mười một giờ hành lang vẫn chật kín. Hãy theo dõi hàng đợi qua từng giờ.

## Dữ liệu

**`hours`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `visit_date` | datetime64 | Ngày |
| `hour` | int | Giờ, 9 = từ 9:00 đến 10:00 |
| `arrivals` | int | Số bệnh nhân đến |
| `doctors` | int | Số bác sĩ trực |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(hours):
    ...
```

## Yêu cầu

- Mỗi bác sĩ khám 4 bệnh nhân một giờ. `capacity` = số bác sĩ × 4.
- `treated` = số nhỏ hơn giữa (người còn chờ từ giờ trước + người mới đến) và capacity.
- `waiting_end` = số bệnh nhân còn chờ khi hết giờ. Mỗi ngày bắt đầu với hàng đợi trống.
- `wait_estimate_min` = `waiting_end` / `capacity` × 60, 0 chữ số: người cuối hàng còn phải chờ bao lâu.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `visit_date` | Ngày |
| 2 | `hour` | Giờ |
| 3 | `arrivals` | Số người đến |
| 4 | `capacity` | Số bệnh nhân có thể khám |
| 5 | `treated` | Số bệnh nhân đã khám |
| 6 | `waiting_end` | Số người còn chờ |
| 7 | `wait_estimate_min` | Thời gian chờ ước tính của người cuối hàng |

**Sắp xếp:** `visit_date`, rồi `hour`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/52 dòng)

| visit_date | hour | arrivals | capacity | treated | waiting_end | wait_estimate_min |
|---|---|---|---|---|---|---|
| 2026-06-01 | 7 | 9 | 12 | 9 | 0 | 0 |
| 2026-06-01 | 8 | 17 | 12 | 12 | 5 | 25 |
| 2026-06-01 | 9 | 15 | 12 | 12 | 8 | 40 |
| 2026-06-01 | 10 | 13 | 12 | 12 | 9 | 45 |
| 2026-06-01 | 11 | 9 | 12 | 12 | 6 | 30 |
| 2026-06-01 | 12 | 6 | 8 | 8 | 4 | 30 |
| 2026-06-01 | 13 | 9 | 12 | 12 | 1 | 5 |
| 2026-06-01 | 14 | 12 | 12 | 12 | 1 | 5 |
| 2026-06-01 | 15 | 11 | 12 | 12 | 0 | 0 |
| 2026-06-01 | 16 | 7 | 12 | 7 | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
