# Doanh thu trên mỗi ghế-km khả dụng (RASK)

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Các hãng bay so sánh chuyến bay bằng **RASK**: doanh thu trên mỗi ghế-km khả dụng.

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

**`routes`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `route_code` | str | Mã đường bay (duy nhất), ví dụ `'HAN-SGN'` |
| `origin` | str | Mã sân bay đi |
| `destination` | str | Mã sân bay đến |
| `distance_km` | int | Khoảng cách (km) |
| `region` | str | `'Domestic'` hoặc `'International'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(flights, routes):
    ...
```

## Yêu cầu

- Tra `distance_km` của mỗi chuyến từ `routes` (dùng `map` với một Series có index là `route_code`; đường bay của mọi chuyến đều tồn tại).
- `rask_cents` = `revenue_usd * 100 / (seats * distance_km)`, làm tròn **2 chữ số thập phân**.
- Trả về mọi chuyến với `flight_id`, `route_code`, `distance_km`, `rask_cents`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `route_code` | Đường bay |
| 3 | `distance_km` | Quãng đường |
| 4 | `rask_cents` | Doanh thu trên ghế-km (cent Mỹ), 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| flight_id | route_code | distance_km | rask_cents |
|---|---|---|---|
| 500 | HAN-ICN | 2730 | 2.44 |
| 501 | DAD-ICN | 2950 | 0 |
| 502 | HAN-SGN | 1160 | 6.19 |
| 503 | SGN-NRT | 4310 | 0 |
| 504 | HAN-ICN | 2730 | 3.3 |
| 505 | SGN-DAD | 610 | 12.3 |
| 506 | HAN-VCA | 800 | 4.55 |
| 507 | HAN-ICN | 2730 | 3.49 |
| 508 | HAN-ICN | 2730 | 0 |
| 509 | SGN-NRT | 4310 | 4.02 |
| 510 | SGN-NRT | 4310 | 1.32 |
| 511 | SGN-DAD | 610 | 10.04 |
| 512 | SGN-DAD | 610 | 24.99 |
| 513 | SGN-NRT | 4310 | 3.12 |
| 514 | HAN-BKK | 980 | 11.42 |
| 515 | SGN-NRT | 4310 | 0 |
| 516 | SGN-PQC | 300 | 23.56 |
| 517 | HAN-VCA | 800 | 5.49 |
| 518 | SGN-DAD | 610 | 19.81 |
| 519 | HAN-BKK | 980 | 0 |
| 520 | HAN-DAD | 630 | 13.9 |
| 521 | HAN-SGN | 1160 | 12.15 |
| 522 | HAN-BKK | 980 | 14.3 |
| 523 | HAN-BKK | 980 | 10.01 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
