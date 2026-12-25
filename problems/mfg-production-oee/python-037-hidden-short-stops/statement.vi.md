# Tìm những lần dừng ngắn không ai ghi lại

> Chủ đề: **Sản xuất và OEE** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Công nhân chỉ ghi lại những lần hỏng dài. Log của máy biết nhiều hơn: nó lưu từng giây mỗi sản phẩm hoàn thành. Cycle time lý tưởng là 60 giây.

## Dữ liệu

**`unit_log`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `machine` | str | Máy |
| `finished_at` | datetime64 | Thời điểm hoàn thành một sản phẩm (dòng chưa sắp xếp) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(unit_log):
    ...
```

## Yêu cầu

- Gap = thời gian giữa hai sản phẩm hoàn thành **của cùng một máy**.
- Dừng ngắn: gap trên 120 đến 300 giây. Dừng dài: gap trên 300 giây.
- Thời gian mất của một lần dừng = gap − 60 giây. `short_min` và `long_min` = thời gian mất tính bằng phút, 1 chữ số.
- `units` = số dòng log.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `machine` | Máy |
| 2 | `units` | Số sản phẩm |
| 3 | `short_stops` | Số lần dừng ngắn |
| 4 | `short_min` | Số phút mất vì dừng ngắn |
| 5 | `long_stops` | Số lần dừng dài |
| 6 | `long_min` | Số phút mất vì dừng dài |

**Sắp xếp:** `machine` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| machine | units | short_stops | short_min | long_stops | long_min |
|---|---|---|---|---|---|
| M1 | 56 | 10 | 25.5 | 2 | 18.3 |
| M2 | 63 | 9 | 25.5 | 2 | 13.9 |
| M3 | 56 | 7 | 19.1 | 2 | 39.3 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
