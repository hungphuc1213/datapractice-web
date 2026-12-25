# Lead time: P50 và P90

> Chủ đề: **Từ đơn hàng đến giao hàng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Website hứa giao "khoảng 3 ngày". Số trung bình trông ổn, nhưng khiếu nại lại đến từ các đơn chậm nhất. Team vận hành muốn biết thời gian điển hình (P50), thời gian mà 9 trên 10 đơn đạt được (P90) và thời gian bị mất ở khâu nào.

## Dữ liệu

**`shipments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn hàng |
| `region` | str | Khu vực |
| `order_date` | datetime64 | Ngày đặt |
| `handover_date` | datetime64 | Ngày kho bàn giao cho tài xế |
| `delivered_date` | datetime64 | Ngày giao, trống khi đang vận chuyển |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(shipments):
    ...
```

## Yêu cầu

- Chỉ giữ đơn đã giao. Lead time = `delivered_date` − `order_date`, tính bằng ngày.
- `p50_days` và `p90_days` = phân vị 50 và 90 của lead time (`quantile`, nội suy mặc định), 1 chữ số.
- `warehouse_share_pct` = tổng số ngày từ lúc đặt đến lúc bàn giao / tổng số ngày lead time × 100, 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | Khu vực |
| 2 | `delivered_orders` | Số đơn đã giao |
| 3 | `p50_days` | Lead time điển hình |
| 4 | `p90_days` | 9 trên 10 đơn đến trong vòng |
| 5 | `warehouse_share_pct` | Phần thời gian nằm ở kho (%) |

**Sắp xếp:** `p90_days` giảm dần, rồi `region` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| region | delivered_orders | p50_days | p90_days | warehouse_share_pct |
|---|---|---|---|---|
| North | 13 | 4 | 6.8 | 35.71 |
| Central | 20 | 4 | 6.2 | 20.93 |
| South | 11 | 4 | 5 | 23.91 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
