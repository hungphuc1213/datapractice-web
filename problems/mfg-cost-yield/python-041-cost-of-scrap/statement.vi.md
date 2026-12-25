# Phế phẩm càng muộn càng đắt

> Chủ đề: **Chi phí, BOM và yield** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Khâu cắt có nhiều phế phẩm nhất. Nó có tốn nhiều tiền nhất không? Một khung bị bỏ sau khi sơn đã dùng nguyên liệu và công của mọi trạm trước đó.

## Dữ liệu

**`stations`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `station` | str | Trạm |
| `step_no` | int | Thứ tự (dòng chưa sắp xếp) |
| `material_cost` | int | Nguyên liệu thêm vào mỗi khung (VND) |
| `work_cost` | int | Công thêm vào mỗi khung (VND) |

**`scrapped`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `frame_id` | int | Khung bị loại |
| `station` | str | Trạm mà sau đó khung bị bỏ |
| `reason` | str | Lý do |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(stations, scrapped):
    ...
```

## Yêu cầu

- `cost_per_frame` = nguyên liệu + công của trạm này **và mọi trạm trước đó**.
- `scrap_cost` = số khung × `cost_per_frame`.
- `cost_share_pct` = tỷ trọng trong tổng chi phí phế phẩm, 1 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station` | Trạm |
| 2 | `frames` | Số khung bị loại |
| 3 | `cost_per_frame` | Tiền đã chi cho mỗi khung |
| 4 | `scrap_cost` | Chi phí phế phẩm |
| 5 | `cost_share_pct` | Tỷ trọng chi phí |

**Sắp xếp:** thứ tự các trạm. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| station | frames | cost_per_frame | scrap_cost | cost_share_pct |
|---|---|---|---|---|
| Cut | 46 | 300000 | 13800000 | 33.9 |
| Weld | 24 | 415000 | 9960000 | 24.4 |
| Paint | 19 | 551000 | 10469000 | 25.7 |
| Assembly | 6 | 1089000 | 6534000 | 16 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
