# Máy nào cần bảo trì trước?

> Chủ đề: **Bảo trì và kế hoạch sản xuất** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Bảo trì phòng ngừa đi theo giờ chạy, không theo lịch. Hãy lập danh sách cho đội bảo trì tính tới 30/6/2026.

## Dữ liệu

**`machines`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `machine` | str | Máy |
| `interval_hours` | int | Số giờ chạy cho phép giữa hai lần bảo trì |
| `hours_per_day` | int | Số giờ chạy mỗi ngày |

**`jobs`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `machine` | str | Máy |
| `job_date` | datetime64 | Ngày |
| `kind` | str | `service` hoặc `repair` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(machines, jobs):
    ...
```

## Yêu cầu

- `last_service` = công việc `service` gần nhất. Sửa chữa không thay thế cho bảo trì.
- `hours_since` = số ngày từ `last_service` đến 2026-06-30 × `hours_per_day`. `used_pct` = số giờ / chu kỳ × 100, 1 chữ số.
- `status`: số giờ bằng hoặc vượt chu kỳ → `Overdue`; từ 80% → `Plan now`; còn lại `OK`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `machine` | Máy |
| 2 | `last_service` | Lần bảo trì gần nhất |
| 3 | `hours_since` | Số giờ chạy từ đó |
| 4 | `used_pct` | Tỷ lệ chu kỳ đã dùng |
| 5 | `status` | Overdue, Plan now hoặc OK |

**Sắp xếp:** `used_pct` giảm dần, rồi `machine`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| machine | last_service | hours_since | used_pct | status |
|---|---|---|---|---|
| M06 | 2026-06-05 | 325 | 130 | Overdue |
| M09 | 2026-04-05 | 516 | 129 | Overdue |
| M01 | 2026-06-02 | 504 | 126 | Overdue |
| M05 | 2026-05-21 | 400 | 100 | Overdue |
| M02 | 2026-06-08 | 396 | 99 | Plan now |
| M07 | 2026-06-03 | 243 | 97.2 | Plan now |
| M08 | 2026-05-02 | 472 | 94.4 | Plan now |
| M03 | 2026-05-24 | 333 | 83.2 | Plan now |
| M04 | 2026-06-23 | 91 | 36.4 | OK |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
