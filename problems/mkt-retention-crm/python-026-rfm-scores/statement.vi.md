# Điểm RFM từ 1 đến 5

> Chủ đề: **Giữ chân khách hàng và CRM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Công cụ CRM cần một mã ba chữ số cho mỗi khách. 555 là khách tốt nhất của shop, 111 là khách gần như đã mất.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | int | Khách hàng |
| `order_date` | datetime64 | Ngày đặt, đến 2026-06-30 |
| `amount` | int | Giá trị đơn (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- `recency_days` = số ngày từ đơn cuối đến 2026-06-30.
- Với mỗi giá trị: xếp hạng khách tăng dần, bằng nhau thì theo thứ tự `customer_id` (`method="first"`). Điểm = hạng / số khách × 5, làm tròn lên.
- Frequency và monetary: giá trị cao = 5. Recency **đảo ngược**: ít ngày = 5 (6 − điểm).
- `rfm` = ba chữ số ghép lại dạng văn bản.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | Khách hàng |
| 2 | `recency_days` | Số ngày từ đơn cuối |
| 3 | `frequency` | Số đơn |
| 4 | `monetary` | Tổng giá trị |
| 5 | `rfm` | Ba chữ số |

**Sắp xếp:** `customer_id`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/28 dòng)

| customer_id | recency_days | frequency | monetary | rfm |
|---|---|---|---|---|
| 1 | 62 | 5 | 2090000 | 344 |
| 2 | 84 | 5 | 2130000 | 244 |
| 3 | 45 | 3 | 1780000 | 423 |
| 4 | 61 | 2 | 1270000 | 322 |
| 5 | 112 | 6 | 3660000 | 245 |
| 6 | 5 | 4 | 2560000 | 534 |
| 7 | 5 | 9 | 3890000 | 555 |
| 8 | 0 | 6 | 2550000 | 544 |
| 9 | 49 | 6 | 3850000 | 445 |
| 10 | 55 | 9 | 3270000 | 355 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
