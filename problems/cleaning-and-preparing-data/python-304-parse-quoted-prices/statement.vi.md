# Chuyển giá dạng text sang số

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. `price_text` lẫn ký hiệu đô la, dấu phân cách hàng nghìn và chữ tự do. Tài chính cần một số thật.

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

- Xóa `$` và `,` khỏi `price_text`, rồi chuyển sang số bằng `pd.to_numeric(..., errors='coerce')`.
- Giá trị không phải số sau khi xóa các ký tự đó (`'N/A'`, `'call'`, `''`) trở thành **thiếu (NaN)**.
- Trả về mọi lượt đặt với `booking_id`, `price_text`, `price_usd`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt lịch |
| 2 | `price_text` | Văn bản gốc |
| 3 | `price_usd` | Giá đã đọc hoặc NaN |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| booking_id | price_text | price_usd |
|---|---|---|
| 7000 | $1,250.00 | 1250 |
| 7001 | N/A | NaN |
| 7002 | 1,200 | 1200 |
| 7003 | 1,875.25 | 1875.25 |
| 7004 | 1,875.25 | 1875.25 |
| 7005 | 850 | 850 |
| 7006 | NaN | NaN |
| 7007 | 2,000 | 2000 |
| 7008 | call | NaN |
| 7009 | 850 | 850 |
| 7010 | 1,875.25 | 1875.25 |
| 7011 | NaN | NaN |
| 7012 | NaN | NaN |
| 7013 | $420 | 420 |
| 7014 | 300.50 | 300.5 |
| 7015 | 650 | 650 |
| 7016 | $420 | 420 |
| 7017 | $95.5 | 95.5 |
| 7018 | 1,875.25 | 1875.25 |
| 7019 | 850 | 850 |
| 7020 | $420 | 420 |
| 7021 | 300.50 | 300.5 |
| 7072 | 850 | 850 |
| 7073 | 850 | 850 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
