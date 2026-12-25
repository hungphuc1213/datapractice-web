# Tìm giao dịch bị trừ tiền hai lần

> Chủ đề: **Thanh toán và gian lận** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Khách phàn nàn bị trừ tiền hai lần cho một lần mua. Máy POS chậm gửi lại cùng một giao dịch sau vài phút. Hãy tìm ra các giao dịch này trước khi có khiếu nại tiếp theo.

## Dữ liệu

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `payment_id` | int | Giao dịch (không theo thứ tự thời gian) |
| `card_id` | int | Thẻ |
| `merchant` | str | Điểm bán |
| `amount` | int | Số tiền (VND) |
| `minute` | int | Số phút tính từ đầu tháng |
| `status` | str | 'success' hoặc 'failed' |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(payments):
    ...
```

## Yêu cầu

- Chỉ dùng giao dịch thành công: thất bại rồi thành công là thử lại bình thường.
- Giao dịch bị tính là trừ hai lần khi giao dịch **thành công liền trước** có cùng thẻ, điểm bán **và** số tiền cách đó tối đa **5 phút** (tính cả 5). Chỉ đếm giao dịch sau.
- Mỗi điểm bán có giao dịch thành công là một dòng, ghi 0 khi không có lần trừ đôi nào. `double_rate_pct` = số lần trừ đôi / số giao dịch thành công × 100, 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `merchant` | Điểm bán |
| 2 | `successful_payments` | Số giao dịch thành công |
| 3 | `double_charges` | Số lần trừ đôi |
| 4 | `amount_to_refund` | Số tiền cần hoàn (VND) |
| 5 | `double_rate_pct` | Tỷ lệ (%) |

**Sắp xếp:** `merchant` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| merchant | successful_payments | double_charges | amount_to_refund | double_rate_pct |
|---|---|---|---|---|
| Cafe | 13 | 1 | 570000 | 7.69 |
| Cinema | 21 | 6 | 1180000 | 28.57 |
| Fuel | 27 | 9 | 2920000 | 33.33 |
| Market | 7 | 2 | 430000 | 28.57 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
