# Lượt đặt đủ điều kiện xuất hóa đơn

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Bộ phận hóa đơn chỉ xuất được cho lượt đặt có tên khách, có thợ được phân công và giá hợp lệ.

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

- `name` = `customer_name` đã strip; tên rỗng được coi là thiếu.
- `price_usd` = `price_text` đọc như bài đọc giá (xóa `$` và `,`, `errors='coerce'`).
- Bỏ các lượt đặt có `name`, `technician_id` hoặc `price_usd` bị thiếu (`dropna(subset=...)`).
- `technician_id` phải là cột **số nguyên** trong kết quả (`astype(int)`).
- Trả về `booking_id`, `name`, `technician_id`, `price_usd`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt lịch |
| 2 | `name` | Tên đã strip |
| 3 | `technician_id` | Thợ (số nguyên) |
| 4 | `price_usd` | Giá đã đọc |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (13/13 dòng)

| booking_id | name | technician_id | price_usd |
|---|---|---|---|
| 7002 | Do Thanh Long | 6 | 1200 |
| 7003 | Hoang Mai Linh | 3 | 1875.25 |
| 7009 | Do  Thanh Long | 4 | 850 |
| 7010 | pham minh duc | 2 | 1875.25 |
| 7013 | Truong Khanh Vy | 1 | 420 |
| 7014 | Le Hoang Cuong | 3 | 300.5 |
| 7015 | vo thu ha | 2 | 650 |
| 7017 | Truong Khanh Vy | 2 | 95.5 |
| 7018 | Bui Lan Anh | 3 | 1875.25 |
| 7019 | truong  khanh vy | 1 | 850 |
| 7020 | Dang  Quoc Huy | 2 | 420 |
| 7021 | Vo Thu Ha | 5 | 300.5 |
| 7073 | Do  Thanh Long | 4 | 850 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
