# Tách số thiết bị và mức khẩn cấp từ mô tả dịch vụ

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Mô tả dịch vụ ẩn chứa hai thông tin hữu ích: số thiết bị được phục vụ và việc có khẩn cấp không.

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

- `units` = con số đứng trước chữ `unit`/`units` (ví dụ `'AC repair - 2 units'` → 2); **1** khi không ghi số.
- `is_urgent` = `True` khi văn bản chứa `urgent` với chữ hoa thường bất kỳ.
- Trả về mọi lượt đặt với `booking_id`, `service_type`, `units` (số nguyên), `is_urgent`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt lịch |
| 2 | `service_type` | Văn bản gốc |
| 3 | `units` | Số thiết bị, 1 khi không ghi |
| 4 | `is_urgent` | True khi khẩn cấp |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| booking_id | service_type | units | is_urgent |
|---|---|---|---|
| 7000 | Electrical wiring | 1 | False |
| 7001 | AC repair - 2 units | 2 | False |
| 7002 | AC repair - 4 units (urgent) | 4 | True |
| 7003 | AC repair - 4 units (urgent) | 4 | True |
| 7004 | Plumbing (urgent) | 1 | True |
| 7005 | plumbing | 1 | False |
| 7006 | Electrical (URGENT) | 1 | True |
| 7007 | plumbing | 1 | False |
| 7008 | AC cleaning - 3 units | 3 | False |
| 7009 | Washing machine repair | 1 | False |
| 7010 | plumbing | 1 | False |
| 7011 | AC cleaning - 3 units | 3 | False |
| 7012 | Electrical (URGENT) | 1 | True |
| 7013 | Water heater install | 1 | False |
| 7014 | Electrical wiring | 1 | False |
| 7015 | Electrical (URGENT) | 1 | True |
| 7016 | plumbing | 1 | False |
| 7017 | Electrical wiring | 1 | False |
| 7018 | AC repair - 1 unit | 1 | False |
| 7019 | Plumbing (urgent) | 1 | True |
| 7020 | AC repair - 4 units (urgent) | 4 | True |
| 7021 | AC repair - 2 units | 2 | False |
| 7072 | plumbing | 1 | False |
| 7073 | Washing machine repair | 1 | False |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
