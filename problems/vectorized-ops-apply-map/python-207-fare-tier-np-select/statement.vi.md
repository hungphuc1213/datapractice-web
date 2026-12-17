# Phân hạng giá vé (np.select)

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Bộ phận giá muốn gắn nhãn mỗi chuyến theo giá vé trung bình mỗi hành khách.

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

- `avg_fare` = `revenue_usd / passengers`, làm tròn **2 chữ số thập phân**; thiếu (NaN) khi `passengers == 0`.
- `fare_tier` (xét theo thứ tự): `'No passengers'` khi `passengers == 0`; `'Budget'` khi `avg_fare < 80`; `'Standard'` khi `avg_fare <= 150`; còn lại `'Premium'`. So sánh bằng trung bình **chưa làm tròn**.
- Trả về mọi chuyến với `flight_id`, `passengers`, `avg_fare`, `fare_tier`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `passengers` | Hành khách |
| 3 | `avg_fare` | Doanh thu mỗi hành khách, 2 chữ số thập phân (NaN khi 0 khách) |
| 4 | `fare_tier` | Nhãn hạng |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| flight_id | passengers | avg_fare | fare_tier |
|---|---|---|---|
| 500 | 150 | 80 | Standard |
| 501 | 0 | NaN | No passengers |
| 502 | 70 | 80 | Standard |
| 503 | 0 | NaN | No passengers |
| 504 | 90 | 180 | Premium |
| 505 | 70 | 75 | Budget |
| 506 | 100 | 80 | Standard |
| 507 | 120 | 150 | Standard |
| 508 | 0 | NaN | No passengers |
| 509 | 70 | 247.5 | Premium |
| 510 | 169 | 63.55 | Budget |
| 511 | 87 | 70.41 | Budget |
| 512 | 169 | 198.44 | Premium |
| 513 | 97 | 249.74 | Premium |
| 514 | 178 | 172.32 | Premium |
| 515 | 0 | NaN | No passengers |
| 516 | 122 | 104.27 | Standard |
| 517 | 45 | 68.38 | Budget |
| 518 | 144 | 229.9 | Premium |
| 519 | 0 | NaN | No passengers |
| 520 | 35 | 175.13 | Premium |
| 521 | 68 | 145.09 | Standard |
| 522 | 175 | 151.38 | Premium |
| 523 | 43 | 159.73 | Premium |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
