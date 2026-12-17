# Chuẩn hóa số điện thoại

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Hệ thống SMS cần mọi số điện thoại về một định dạng: 10 chữ số bắt đầu bằng `0`.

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

- Chỉ giữ chữ số của `phone` (`str.replace(r'\D', '', regex=True)`).
- Số bắt đầu bằng mã quốc gia `84` và dài 11 chữ số thành `0` + phần còn lại (ví dụ `'84901234567'` → `'0901234567'`).
- `phone_clean` là kết quả khi có đúng **10 chữ số và bắt đầu bằng `0`**, ngược lại là **thiếu (NaN)** (kể cả khi `phone` bị thiếu).
- Trả về mọi lượt đặt với `booking_id`, `phone`, `phone_clean`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt lịch |
| 2 | `phone` | Số gốc |
| 3 | `phone_clean` | Số 10 chữ số hoặc NaN |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| booking_id | phone | phone_clean |
|---|---|---|
| 7000 | 0984.687.885 | 0984687885 |
| 7001 | +84 901-234-567 | 0901234567 |
| 7002 | (090) 1234567 | 0901234567 |
| 7003 | 0901 23 45 | NaN |
| 7004 | 84938544728 | 0938544728 |
| 7005 | 84949977760 | 0949977760 |
| 7006 | 0976 895 791 | 0976895791 |
| 7007 | +84 904-719-788 | 0904719788 |
| 7008 | 84990989297 | 0990989297 |
| 7009 | +84 981-932-198 | 0981932198 |
| 7010 | 0981 778 003 | 0981778003 |
| 7011 | 0986 408 659 | 0986408659 |
| 7012 | 0919 670 403 | 0919670403 |
| 7013 | (091) 0264735 | 0910264735 |
| 7014 | 84924533616 | 0924533616 |
| 7015 | +84 974-073-921 | 0974073921 |
| 7016 | NaN | NaN |
| 7017 | +84 905-872-396 | 0905872396 |
| 7018 | NaN | NaN |
| 7019 | 0974 552 358 | 0974552358 |
| 7020 | (095) 8193877 | 0958193877 |
| 7021 | (099) 8368728 | 0998368728 |
| 7072 | 84949977760 | 0949977760 |
| 7073 | +84 981-932-198 | 0981932198 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
