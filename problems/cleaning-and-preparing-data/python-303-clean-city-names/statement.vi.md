# Làm sạch tên thành phố

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Tên thành phố được gõ tự do. Marketing cần một tên chính thức cho mỗi thành phố.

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

- Tạo key bằng `city.str.strip().str.lower()`.
- Ánh xạ: `'ho chi minh city'`, `'hcmc'`, `'saigon'` → `'Ho Chi Minh City'`; `'ha noi'`, `'hanoi'` → `'Hanoi'`; `'da nang'`, `'danang'` → `'Da Nang'`; `'can tho'` → `'Can Tho'`.
- Thành phố bị thiếu hoặc rỗng → `'Unknown'`.
- Trả về mọi lượt đặt với `booking_id`, `city_clean`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt lịch |
| 2 | `city_clean` | Tên chính thức hoặc 'Unknown' |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| booking_id | city_clean |
|---|---|
| 7000 | Ho Chi Minh City |
| 7001 | Hanoi |
| 7002 | Ho Chi Minh City |
| 7003 | Unknown |
| 7004 | Hanoi |
| 7005 | Da Nang |
| 7006 | Ho Chi Minh City |
| 7007 | Hanoi |
| 7008 | Ho Chi Minh City |
| 7009 | Unknown |
| 7010 | Hanoi |
| 7011 | Da Nang |
| 7012 | Da Nang |
| 7013 | Unknown |
| 7014 | Can Tho |
| 7015 | Hanoi |
| 7016 | Hanoi |
| 7017 | Can Tho |
| 7018 | Ho Chi Minh City |
| 7019 | Da Nang |
| 7020 | Ho Chi Minh City |
| 7021 | Unknown |
| 7072 | Da Nang |
| 7073 | Unknown |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
