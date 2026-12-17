# Map loại máy bay sang hãng sản xuất

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Báo cáo kỹ thuật được nhóm theo hãng sản xuất. Hãy ánh xạ mỗi mã máy bay sang hãng sản xuất.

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

- Ánh xạ: `'A320'`, `'A321'` → `'Airbus'`; `'B737'`, `'B787'` → `'Boeing'`; `'ATR72'` → `'ATR'`; `'E190'` → `'Embraer'`.
- Mọi mã khác (ví dụ máy bay thuê) → `'Other'`.
- Trả về mọi chuyến với `flight_id`, `aircraft`, `manufacturer`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `aircraft` | Mã máy bay |
| 3 | `manufacturer` | Hãng sản xuất hoặc 'Other' |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| flight_id | aircraft | manufacturer |
|---|---|---|
| 500 | A320 | Airbus |
| 501 | B737 | Boeing |
| 502 | Q400 | Other |
| 503 | ATR72 | ATR |
| 504 | A320 | Airbus |
| 505 | ATR72 | ATR |
| 506 | A321 | Airbus |
| 507 | B737 | Boeing |
| 508 | A321 | Airbus |
| 509 | E190 | Embraer |
| 510 | B737 | Boeing |
| 511 | E190 | Embraer |
| 512 | A321 | Airbus |
| 513 | A320 | Airbus |
| 514 | B787 | Boeing |
| 515 | E190 | Embraer |
| 516 | A320 | Airbus |
| 517 | ATR72 | ATR |
| 518 | B787 | Boeing |
| 519 | B737 | Boeing |
| 520 | ATR72 | ATR |
| 521 | ATR72 | ATR |
| 522 | B737 | Boeing |
| 523 | ATR72 | ATR |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
