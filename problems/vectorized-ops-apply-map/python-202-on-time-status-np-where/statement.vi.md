# Gắn nhãn chuyến bay: đúng giờ, trễ hay hủy

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Dashboard vận hành hiển thị trạng thái cho mỗi chuyến. Một chuyến được coi là đúng giờ khi đến trễ tối đa 15 phút.

Bài này chỉ dùng bảng `flights`.

## Dữ liệu

**`flights`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `flight_id` | int | Mã chuyến bay (duy nhất) |
| `route_code` | str | Đường bay (`routes.route_code`) |
| `flight_date` | datetime64 | Ngày khởi hành |
| `aircraft` | str | Mã loại máy bay, ví dụ `'A320'`, `'B737'`, `'ATR72'` |
| `seats` | int | Số ghế trên máy bay |
| `passengers` | int | Số hành khách (`0` với chuyến bị hủy) |
| `revenue_usd` | float | Doanh thu vé (USD) (`0` với chuyến bị hủy) |
| `delay_min` | int | Số phút trễ khi đến (âm = đến sớm); **thiếu (NaN)** khi chuyến bị hủy |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(flights):
    ...
```

## Yêu cầu

- `status` = `'Cancelled'` khi `delay_min` bị thiếu, `'On time'` khi `delay_min <= 15`, còn lại là `'Delayed'`.
- Trả về mọi chuyến với `flight_id`, `delay_min`, `status`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `delay_min` | Số phút trễ (NaN khi bị hủy) |
| 3 | `status` | 'On time' / 'Delayed' / 'Cancelled' |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| flight_id | delay_min | status |
|---|---|---|
| 500 | 15 | On time |
| 501 | NaN | Cancelled |
| 502 | 16 | Delayed |
| 503 | 61 | Delayed |
| 504 | 160 | Delayed |
| 505 | -5 | On time |
| 506 | 0 | On time |
| 507 | 45 | Delayed |
| 508 | NaN | Cancelled |
| 509 | 61 | Delayed |
| 510 | 130 | Delayed |
| 511 | 40 | Delayed |
| 512 | 95 | Delayed |
| 513 | 0 | On time |
| 514 | 95 | Delayed |
| 515 | NaN | Cancelled |
| 516 | 25 | Delayed |
| 517 | 75 | Delayed |
| 518 | 8 | On time |
| 519 | NaN | Cancelled |
| 520 | -5 | On time |
| 521 | 180 | Delayed |
| 522 | -5 | On time |
| 523 | 130 | Delayed |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
