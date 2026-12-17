# Load factor của mỗi chuyến bay

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Bộ phận quản lý doanh thu theo dõi **hệ số lấp đầy**: tỉ lệ ghế được bán trên mỗi chuyến bay.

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

- `load_factor_pct` = `passengers / seats * 100`, làm tròn **1 chữ số thập phân**.
- Trả về mọi chuyến với `flight_id`, `route_code`, `passengers`, `seats`, `load_factor_pct`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `route_code` | Đường bay |
| 3 | `passengers` | Hành khách |
| 4 | `seats` | Số ghế |
| 5 | `load_factor_pct` | Hệ số lấp đầy (%), 1 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| flight_id | route_code | passengers | seats | load_factor_pct |
|---|---|---|---|---|
| 500 | HAN-ICN | 150 | 180 | 83.3 |
| 501 | DAD-ICN | 0 | 189 | 0 |
| 502 | HAN-SGN | 70 | 78 | 89.7 |
| 503 | SGN-NRT | 0 | 70 | 0 |
| 504 | HAN-ICN | 90 | 180 | 50 |
| 505 | SGN-DAD | 70 | 70 | 100 |
| 506 | HAN-VCA | 100 | 220 | 45.5 |
| 507 | HAN-ICN | 120 | 189 | 63.5 |
| 508 | HAN-ICN | 0 | 220 | 0 |
| 509 | SGN-NRT | 70 | 100 | 70 |
| 510 | SGN-NRT | 169 | 189 | 89.4 |
| 511 | SGN-DAD | 87 | 100 | 87 |
| 512 | SGN-DAD | 169 | 220 | 76.8 |
| 513 | SGN-NRT | 97 | 180 | 53.9 |
| 514 | HAN-BKK | 178 | 274 | 65 |
| 515 | SGN-NRT | 0 | 100 | 0 |
| 516 | SGN-PQC | 122 | 180 | 67.8 |
| 517 | HAN-VCA | 45 | 70 | 64.3 |
| 518 | SGN-DAD | 144 | 274 | 52.6 |
| 519 | HAN-BKK | 0 | 189 | 0 |
| 520 | HAN-DAD | 35 | 70 | 50 |
| 521 | HAN-SGN | 68 | 70 | 97.1 |
| 522 | HAN-BKK | 175 | 189 | 92.6 |
| 523 | HAN-BKK | 43 | 70 | 61.4 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
