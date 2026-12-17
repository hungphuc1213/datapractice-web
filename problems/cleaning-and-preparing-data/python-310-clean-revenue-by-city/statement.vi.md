# Doanh thu theo thành phố sau khi làm sạch (quy trình đầy đủ)

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Ban lãnh đạo muốn doanh thu đã hoàn thành theo thành phố, chỉ tính sau khi làm đủ các bước làm sạch.

Bài này chỉ dùng bảng `bookings`.

## Dữ liệu

**`bookings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `booking_id` | int | Mã đặt lịch (duy nhất). Lượt đặt bị app gửi lại sẽ có mã mới |
| `customer_name` | str | Tên khách như đã gõ: thừa khoảng trắng, chữ hoa thường bất kỳ; có thể thiếu hoặc rỗng |
| `phone` | str | Số điện thoại như đã gõ, ví dụ `'0901 234 567'`, `'+84 901-234-567'`, `'(090) 1234567'`; có thể thiếu |
| `city` | str | Thành phố như đã gõ: `'Ho Chi Minh City'`, `'hcmc'`, `' Saigon '`, `'Ha Noi'`, `'hanoi'`...; có thể thiếu hoặc rỗng |
| `service_type` | str | Mô tả dịch vụ như đã gõ, ví dụ `'AC repair - 2 units'`, `'Plumbing (urgent)'` |
| `technician_id` | int | Thợ được phân công (`technicians.technician_id`); thiếu khi chưa phân công |
| `booked_at` | datetime64 | Ngày đặt lịch |
| `price_text` | str | Giá báo dạng văn bản: `'$1,250.00'`, `'850'`, `'1,200'`; giá trị không hợp lệ như `'N/A'`, `'call'`, `''` |
| `technician_rating` | float | Đánh giá của khách 1.0-5.0; thiếu khi khách không đánh giá |
| `status` | str | Trạng thái như đã gõ: `'Completed'`, `'done '`, `'CANCELLED'`, `'canceled'`, `'pending'`, `'New'`... |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(bookings):
    ...
```

## Yêu cầu

1. Bỏ các bản gửi lại: trùng trên mọi cột trừ `booking_id`, giữ `booking_id` nhỏ nhất.
2. Làm sạch `city` đúng như bài làm sạch thành phố (thiếu hoặc rỗng → `'Unknown'`).
3. Làm sạch `status` đúng như bài trạng thái và chỉ giữ lượt đặt `'completed'`.
4. Đọc `price_text` (xóa `$` và `,`, `errors='coerce'`) và bỏ lượt đặt không có giá hợp lệ.
5. Theo từng thành phố sạch: `completed_jobs` (số lượt) và `revenue_usd` (tổng giá, làm tròn 2 chữ số thập phân).
- Trả về `city`, `completed_jobs`, `revenue_usd`, sắp theo `revenue_usd` từ cao xuống thấp, rồi `city`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố sạch |
| 2 | `completed_jobs` | Số lượt hoàn thành có giá hợp lệ |
| 3 | `revenue_usd` | Tổng giá, 2 chữ số thập phân |

**Sắp xếp:** `revenue_usd` giảm dần, rồi `city` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| city | completed_jobs | revenue_usd |
|---|---|---|
| Hanoi | 4 | 6400.5 |
| Ho Chi Minh City | 1 | 1250 |
| Da Nang | 1 | 850 |
| Can Tho | 1 | 300.5 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
