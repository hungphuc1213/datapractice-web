# Loại bỏ lượt đặt bị gửi trùng

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Một lỗi trong app gửi lại một số lượt đặt: bản sao giống hệt ngoại trừ `booking_id` mới.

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

- Hai lượt đặt là trùng khi **mọi cột trừ `booking_id`** giống hệt nhau (giá trị thiếu bằng giá trị thiếu).
- Chỉ giữ lượt đặt **đầu tiên** của mỗi nhóm trùng (`booking_id` nhỏ nhất), bỏ các bản sao.
- Trả về `booking_id`, `customer_name`, `status` của các lượt đặt được giữ.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt lịch |
| 2 | `customer_name` | Tên như đã lưu |
| 3 | `status` | Trạng thái như đã lưu |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (22/22 dòng)

| booking_id | customer_name | status |
|---|---|---|
| 7000 |  | Completed |
| 7001 | hoang mai linh | canceled |
| 7002 | Do Thanh Long | pending |
| 7003 | Hoang Mai Linh | on hold |
| 7004 | HOANG MAI LINH | done |
| 7005 | Le Hoang Cuong | Completed |
| 7006 | Dang Quoc Huy | COMPLETE |
| 7007 | Hoang  Mai Linh | COMPLETE |
| 7008 | Phan  Bao Chau | Completed |
| 7009 | Do  Thanh Long | New |
| 7010 | pham minh duc | Completed |
| 7011 | LE HOANG CUONG | Cancel |
| 7012 | Phan  Bao Chau | on hold |
| 7013 | Truong Khanh Vy | Cancel |
| 7014 | Le Hoang Cuong | COMPLETE |
| 7015 | vo thu ha | Done |
| 7016 | NaN | CANCELLED |
| 7017 | Truong Khanh Vy | on hold |
| 7018 | Bui Lan Anh | pending |
| 7019 | truong  khanh vy | CANCELLED |
| 7020 | Dang  Quoc Huy | pending |
| 7021 | Vo Thu Ha | pending |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
