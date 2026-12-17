# Tạo thông báo trạng thái cho hành khách (apply)

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Ứng dụng di động hiển thị một thông báo ngắn cho mỗi chuyến, ghép từ nhiều cột.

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

- `message` = `'Cancelled'` khi `delay_min` bị thiếu; `'Delayed <n> min'` khi `delay_min > 0` (ví dụ `'Delayed 25 min'`, `n` là số nguyên); còn lại `'On time - <p> passengers'` (ví dụ `'On time - 150 passengers'`).
- Trả về mọi chuyến với `flight_id`, `message`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `message` | Nội dung thông báo |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| flight_id | message |
|---|---|
| 500 | Delayed 15 min |
| 501 | Cancelled |
| 502 | Delayed 16 min |
| 503 | Delayed 61 min |
| 504 | Delayed 160 min |
| 505 | On time - 70 passengers |
| 506 | On time - 100 passengers |
| 507 | Delayed 45 min |
| 508 | Cancelled |
| 509 | Delayed 61 min |
| 510 | Delayed 130 min |
| 511 | Delayed 40 min |
| 512 | Delayed 95 min |
| 513 | On time - 97 passengers |
| 514 | Delayed 95 min |
| 515 | Cancelled |
| 516 | Delayed 25 min |
| 517 | Delayed 75 min |
| 518 | Delayed 8 min |
| 519 | Cancelled |
| 520 | On time - 35 passengers |
| 521 | Delayed 180 min |
| 522 | On time - 175 passengers |
| 523 | Delayed 130 min |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
