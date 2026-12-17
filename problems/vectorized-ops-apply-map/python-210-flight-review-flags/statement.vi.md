# Gắn cờ chuyến bay cần rà soát

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Mỗi Thứ Hai nhóm mạng bay xem xét các chuyến đã khai thác có vấn đề theo một trong ba quy tắc.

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

- Chỉ các chuyến đã khai thác (`passengers > 0`). Tra `region` của mỗi chuyến từ `routes` bằng `map`.
- `load_factor_pct` = `passengers / seats * 100`, làm tròn **1 chữ số thập phân** (so sánh bằng giá trị chưa làm tròn).
- `flag` (quy tắc khớp đầu tiên được chọn): `'Long delay'` khi `delay_min > 120`; `'Empty international'` khi `region == 'International'` và hệ số lấp đầy `< 60`; `'Empty domestic'` khi `region == 'Domestic'` và hệ số lấp đầy `< 50`.
- Chỉ trả về các chuyến bị gắn cờ với `flight_id`, `route_code`, `region`, `load_factor_pct`, `delay_min`, `flag`, sắp theo `flag`, rồi `flight_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `route_code` | Đường bay |
| 3 | `region` | Khu vực của đường bay |
| 4 | `load_factor_pct` | Hệ số lấp đầy %, 1 chữ số thập phân |
| 5 | `delay_min` | Số phút trễ |
| 6 | `flag` | Quy tắc đã khớp |

**Sắp xếp:** `flag` tăng dần, rồi `flight_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| flight_id | route_code | region | load_factor_pct | delay_min | flag |
|---|---|---|---|---|---|
| 506 | HAN-VCA | Domestic | 45.5 | 0 | Empty domestic |
| 513 | SGN-NRT | International | 53.9 | 0 | Empty international |
| 504 | HAN-ICN | International | 50 | 160 | Long delay |
| 510 | SGN-NRT | International | 89.4 | 130 | Long delay |
| 521 | HAN-SGN | Domestic | 97.1 | 180 | Long delay |
| 523 | HAN-BKK | International | 61.4 | 130 | Long delay |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
