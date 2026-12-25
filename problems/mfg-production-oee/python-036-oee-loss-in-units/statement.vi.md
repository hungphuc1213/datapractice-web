# Tổn thất OEE đổi ra số sản phẩm

> Chủ đề: **Sản xuất và OEE** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Trưởng ca không quen nghĩ bằng phần trăm. Hãy đổi tổn thất của từng chuyền thành số chi tiết không được làm ra hoặc phải bỏ đi.

## Dữ liệu

**`shifts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `shift_date` | datetime64 | Ngày |
| `line` | str | Chuyền |
| `planned_min` | int | Số phút kế hoạch |
| `run_min` | int | Số phút chạy |
| `ideal_cycle_min` | float | Số phút lý tưởng mỗi sản phẩm |
| `total_units` | int | Số sản phẩm làm ra |
| `good_units` | int | Số sản phẩm đạt |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(shifts):
    ...
```

## Yêu cầu

- Cộng qua các ca của chuyền: `possible` = kế hoạch / cycle lý tưởng; `lost_downtime` = (kế hoạch − chạy) / cycle lý tưởng; `lost_speed` = chạy / cycle lý tưởng − tổng sản phẩm; `lost_quality` = tổng − đạt. 0 chữ số.
- Kiểm tra: possible − ba tổn thất = sản phẩm đạt.
- `oee_pct` = sản phẩm đạt / possible × 100, 1 chữ số. `biggest_loss` = `Downtime`, `Speed` hoặc `Quality`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `line` | Chuyền |
| 2 | `possible` | Số có thể làm |
| 3 | `lost_downtime` | Mất do dừng máy |
| 4 | `lost_speed` | Mất do tốc độ |
| 5 | `lost_quality` | Mất do chất lượng |
| 6 | `oee_pct` | OEE |
| 7 | `biggest_loss` | Tổn thất lớn nhất |

**Sắp xếp:** `line` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| line | possible | lost_downtime | lost_speed | lost_quality | oee_pct | biggest_loss |
|---|---|---|---|---|---|---|
| Line 1 | 1800 | 418 | 93 | 40 | 69.4 | Downtime |
| Line 2 | 5400 | 334 | 1560 | 73 | 63.6 | Speed |
| Line 3 | 1575 | 149 | 132 | 186 | 70.3 | Quality |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
