# Mô phỏng chính sách đặt hàng

> Chủ đề: **Hoạch định tồn kho** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Trước khi thay đổi reorder point ở kho thật, hãy thử trên 30 ngày nhu cầu trong quá khứ. Mô phỏng cho thấy điều gì sẽ xảy ra, từng ngày một.

## Dữ liệu

**`demand`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | str | Sản phẩm |
| `day_no` | int | Ngày 1 đến 30 |
| `units` | int | Số lượng khách cần |

**`policy`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | str | Sản phẩm |
| `opening_stock` | int | Tồn kho sáng ngày 1 |
| `reorder_point` | int | Reorder point |
| `order_quantity` | int | Số lượng mỗi lần đặt |
| `lead_time_days` | int | Lead time |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(demand, policy):
    ...
```

## Yêu cầu

- Mỗi ngày theo thứ tự: (1) nhận các đơn về hôm nay, (2) xuất hàng theo nhu cầu; phần thiếu là **mất**, (3) buổi tối, nếu tồn kho **+ hàng đang về** ≤ `reorder_point` thì đặt một đơn. Hàng về vào sáng ngày hiện tại + `lead_time_days`.
- `stockout_days` = số ngày có hàng bị thiếu; `fill_rate_pct` = số lượng đáp ứng / số lượng cần × 100, 2 chữ số.
- `average_stock` = trung bình của 30 mức tồn buổi tối, 1 chữ số. Đơn còn đang về ở ngày 30 vẫn tính vào `orders`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | Sản phẩm |
| 2 | `orders` | Số lần đặt hàng |
| 3 | `stockout_days` | Số ngày hết hàng |
| 4 | `lost_units` | Số lượng mất |
| 5 | `fill_rate_pct` | Fill rate (%) |
| 6 | `average_stock` | Tồn trung bình buổi tối |

**Sắp xếp:** `sku` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| sku | orders | stockout_days | lost_units | fill_rate_pct | average_stock |
|---|---|---|---|---|---|
| Coffee | 3 | 1 | 7 | 97.43 | 41.3 |
| Rice | 4 | 0 | 0 | 100 | 68.8 |
| Soap | 4 | 1 | 7 | 97.24 | 33.8 |
| Tea | 4 | 0 | 0 | 100 | 108.8 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
