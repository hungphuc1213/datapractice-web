# Chi phí thật của một đơn giao thành công

> Chủ đề: **Chi phí vận chuyển và COD** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Một lần giao thất bại tốn gần bằng một lần thành công: tài xế, xăng xe và thời gian đều đã bỏ ra. Hãy so sánh các hub theo chi phí thật của một đơn giao **thành công**.

## Dữ liệu

**`routes`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `route_id` | int | Tuyến giao |
| `hub` | str | Hub |
| `route_cost` | int | Chi phí cả tuyến (VND) |

**`stops`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `route_id` | int | Tuyến giao |
| `order_id` | int | Đơn hàng; giao lại ở tuyến sau khi thất bại |
| `attempt_no` | int | 1 = lần giao đầu |
| `outcome` | str | 'delivered' hoặc 'failed' |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(routes, stops):
    ...
```

## Yêu cầu

- `orders` = số đơn khác nhau của hub; `delivered_orders` = số đơn khác nhau cuối cùng đã giao được.
- `first_attempt_pct` = số đơn giao được ngay lần 1 / `orders` × 100, 2 chữ số.
- `cost_per_delivery` = tổng `route_cost` của hub / `delivered_orders`, 0 chữ số. Mỗi tuyến chỉ trả tiền một lần, dù có bao nhiêu điểm dừng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `hub` | Hub |
| 2 | `orders` | Số đơn xử lý |
| 3 | `delivered_orders` | Số đơn giao được |
| 4 | `first_attempt_pct` | Tỷ lệ giao được lần đầu (%) |
| 5 | `cost_per_delivery` | Chi phí mỗi đơn giao thành công (VND) |

**Sắp xếp:** `cost_per_delivery` giảm dần, rồi `hub` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| hub | orders | delivered_orders | first_attempt_pct | cost_per_delivery |
|---|---|---|---|---|
| Ha Noi | 23 | 21 | 65.22 | 109048 |
| Ho Chi Minh | 34 | 33 | 76.47 | 104848 |
| Da Nang | 25 | 23 | 72 | 74783 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
