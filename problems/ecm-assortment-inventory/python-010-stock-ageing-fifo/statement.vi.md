# Hàng tồn đã bao nhiêu tuổi? (FIFO)

> Chủ đề: **Danh mục hàng và tồn kho** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Finance phải giảm giá trị hàng tồn lâu. Hệ thống biết ngày nhập và tổng số đã bán, nhưng không biết còn lại những cái nào. Theo FIFO (nhập trước, xuất trước), hàng cũ nhất ra trước.

## Dữ liệu

**`receipts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | str | Sản phẩm |
| `received_date` | datetime64 | Ngày nhập (dòng chưa sắp xếp) |
| `units` | int | Số lượng nhập |

**`sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | str | Sản phẩm |
| `units_sold` | int | Tổng số bán từ 1/1 đến 30/6/2026 |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(receipts, sales):
    ...
```

## Yêu cầu

- Số đã bán được lấy từ các lô nhập **cũ nhất** trước. Trước ngày 1/1 không có tồn kho.
- Tuổi tính đến **30/6/2026**: `age_0_60` (≤ 60 ngày), `age_61_120` (61 đến 120), `age_over_120` (trên 120). Đều tính bằng số lượng.
- `old_stock_pct` = `age_over_120` / `stock_units` × 100, 2 chữ số; `NaN` khi không còn tồn. Vẫn giữ sản phẩm đó trong kết quả.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | Sản phẩm |
| 2 | `stock_units` | Số lượng còn lại |
| 3 | `age_0_60` | 0 đến 60 ngày |
| 4 | `age_61_120` | 61 đến 120 ngày |
| 5 | `age_over_120` | Trên 120 ngày |
| 6 | `old_stock_pct` | % trên 120 ngày |

**Sắp xếp:** `sku` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| sku | stock_units | age_0_60 | age_61_120 | age_over_120 | old_stock_pct |
|---|---|---|---|---|---|
| SKU-01 | 0 | 0 | 0 | 0 |  |
| SKU-02 | 88 | 83 | 5 | 0 | 0 |
| SKU-03 | 223 | 134 | 0 | 89 | 39.91 |
| SKU-04 | 413 | 218 | 83 | 112 | 27.12 |
| SKU-05 | 194 | 194 | 0 | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
