# Chia load factor thành 4 nhóm tứ phân vị (qcut)

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Bộ phận quản lý doanh thu chia các chuyến đã khai thác thành bốn nhóm bằng nhau theo hệ số lấp đầy.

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

- Chỉ các chuyến đã khai thác (`passengers > 0`).
- `load_factor` = `passengers / seats` (không làm tròn khi tính).
- `quartile` = `'Q1'` (25% thấp nhất) … `'Q4'` (25% cao nhất), tính bằng `pd.qcut` trên hệ số lấp đầy **đã xếp hạng, bằng nhau thì theo `flight_id`**: `load_factor.rank(method='first')` sau khi sắp các chuyến theo `flight_id`.
- Trả về `flight_id`, `load_factor` làm tròn **3 chữ số thập phân**, `quartile` (văn bản).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `load_factor` | passengers / seats, 3 chữ số thập phân |
| 3 | `quartile` | 'Q1' … 'Q4' |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (19/19 dòng)

| flight_id | load_factor | quartile |
|---|---|---|
| 500 | 0.833 | Q3 |
| 502 | 0.897 | Q4 |
| 504 | 0.5 | Q1 |
| 505 | 1 | Q4 |
| 506 | 0.455 | Q1 |
| 507 | 0.635 | Q2 |
| 509 | 0.7 | Q3 |
| 510 | 0.894 | Q4 |
| 511 | 0.87 | Q3 |
| 512 | 0.768 | Q3 |
| 513 | 0.539 | Q1 |
| 514 | 0.65 | Q2 |
| 516 | 0.678 | Q2 |
| 517 | 0.643 | Q2 |
| 518 | 0.526 | Q1 |
| 520 | 0.5 | Q1 |
| 521 | 0.971 | Q4 |
| 522 | 0.926 | Q4 |
| 523 | 0.614 | Q2 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
