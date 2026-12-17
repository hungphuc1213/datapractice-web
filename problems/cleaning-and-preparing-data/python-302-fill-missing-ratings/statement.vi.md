# Điền rating bị thiếu bằng median

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Dashboard chất lượng không thể hiện đánh giá trống. Đánh giá bị thiếu được điền bằng trung vị của các đánh giá đã có, và được đánh dấu.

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

- `rating_filled` = `technician_rating`, hoặc **trung vị của mọi đánh giá không thiếu** khi bị thiếu.
- `was_missing` = `True` khi đánh giá được điền, ngược lại `False`.
- Trả về mọi lượt đặt với `booking_id`, `rating_filled`, `was_missing`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt lịch |
| 2 | `rating_filled` | Đánh giá hoặc trung vị |
| 3 | `was_missing` | True khi được điền |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| booking_id | rating_filled | was_missing |
|---|---|---|
| 7000 | 3 | False |
| 7001 | 3.5 | True |
| 7002 | 2 | False |
| 7003 | 5 | False |
| 7004 | 3.5 | True |
| 7005 | 5 | False |
| 7006 | 3.5 | True |
| 7007 | 2 | False |
| 7008 | 3.5 | True |
| 7009 | 5 | False |
| 7010 | 3.5 | False |
| 7011 | 2 | False |
| 7012 | 3 | False |
| 7013 | 3.5 | True |
| 7014 | 3.5 | True |
| 7015 | 2 | False |
| 7016 | 3.5 | True |
| 7017 | 3.5 | False |
| 7018 | 4 | False |
| 7019 | 4.5 | False |
| 7020 | 3.5 | False |
| 7021 | 3.5 | True |
| 7072 | 5 | False |
| 7073 | 5 | False |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
