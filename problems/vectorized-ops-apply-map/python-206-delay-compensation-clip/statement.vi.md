# Giới hạn tiền bồi thường trễ chuyến (clip)

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. SkyRoute tặng voucher cho mỗi hành khách khi chuyến trễ lâu: 2 USD cho mỗi phút vượt quá 60 phút đầu, tối đa 200 USD. Chuyến bị hủy luôn được mức tối đa.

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

- `voucher_usd` = `(delay_min - 60) * 2`, giới hạn trong khoảng **0 đến 200** (không có voucher âm).
- Chuyến bị hủy (`delay_min` bị thiếu) được **200**.
- Trả về mọi chuyến với `flight_id`, `delay_min`, `voucher_usd`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `flight_id` | Mã chuyến |
| 2 | `delay_min` | Số phút trễ (NaN khi bị hủy) |
| 3 | `voucher_usd` | Voucher mỗi hành khách, 0-200 |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (24/24 dòng)

| flight_id | delay_min | voucher_usd |
|---|---|---|
| 500 | 15 | 0 |
| 501 | NaN | 200 |
| 502 | 16 | 0 |
| 503 | 61 | 2 |
| 504 | 160 | 200 |
| 505 | -5 | 0 |
| 506 | 0 | 0 |
| 507 | 45 | 0 |
| 508 | NaN | 200 |
| 509 | 61 | 2 |
| 510 | 130 | 140 |
| 511 | 40 | 0 |
| 512 | 95 | 70 |
| 513 | 0 | 0 |
| 514 | 95 | 70 |
| 515 | NaN | 200 |
| 516 | 25 | 0 |
| 517 | 75 | 30 |
| 518 | 8 | 0 |
| 519 | NaN | 200 |
| 520 | -5 | 0 |
| 521 | 180 | 200 |
| 522 | -5 | 0 |
| 523 | 130 | 140 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
