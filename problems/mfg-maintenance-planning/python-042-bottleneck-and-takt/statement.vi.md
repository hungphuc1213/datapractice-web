# Takt, bottleneck và số xe còn thiếu

> Chủ đề: **Bảo trì và kế hoạch sản xuất** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Mỗi chuyền có giao đủ số khách đặt mỗi ngày không? Một số trạm có hai vị trí làm việc song song.

## Dữ liệu

**`stations`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `line` | str | Chuyền |
| `station` | str | Trạm |
| `cycle_s` | int | Số giây mỗi sản phẩm tại một vị trí |
| `workplaces` | int | Số vị trí song song |

**`demand`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `line` | str | Chuyền |
| `available_min` | int | Số phút làm việc mỗi ngày |
| `units_per_day` | int | Số sản phẩm khách đặt mỗi ngày |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(stations, demand):
    ...
```

## Yêu cầu

- `takt_s` = số giây có sẵn / số sản phẩm được đặt, 1 chữ số.
- Cycle hiệu dụng của trạm = `cycle_s` / `workplaces`. `bottleneck` = trạm có cycle hiệu dụng dài nhất (bằng nhau: đứng trước theo bảng chữ cái).
- `capacity` = số giây có sẵn / cycle hiệu dụng của bottleneck, làm tròn **xuống**.
- `missing_units` = số được đặt − capacity, tối thiểu 0.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `line` | Chuyền |
| 2 | `takt_s` | Takt time tính bằng giây |
| 3 | `bottleneck` | Bottleneck |
| 4 | `capacity` | Số sản phẩm làm được mỗi ngày |
| 5 | `missing_units` | Số còn thiếu mỗi ngày |

**Sắp xếp:** `line` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| line | takt_s | bottleneck | capacity | missing_units |
|---|---|---|---|---|
| City | 103.4 | Paint | 225 | 36 |
| Kids | 97.8 | Paint | 270 | 6 |
| Mountain | 67.5 | Inspect | 284 | 116 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
