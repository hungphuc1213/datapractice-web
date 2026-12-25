# Tiền COD nào thật sự quá hạn?

> Chủ đề: **Chi phí vận chuyển và COD** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Đơn vị vận chuyển phải chuyển tiền trong vòng 7 ngày sau khi giao. Ngày 30/6/2026 còn một khoản lớn chưa về. Có thể phần lớn chỉ là chưa đến hạn.

## Dữ liệu

**`parcels`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `parcel_id` | int | Kiện đã giao |
| `carrier` | str | Đơn vị vận chuyển |
| `delivered_date` | datetime64 | Ngày giao |
| `cod_amount` | int | Tiền thu hộ (VND) |

**`transfers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `transfer_id` | int | Lần chuyển |
| `parcel_id` | int | Kiện hàng; một kiện có thể được trả làm hai lần |
| `amount` | int | Số tiền nhận (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(parcels, transfers):
    ...
```

## Yêu cầu

- Số tiền còn thiếu của một kiện = `cod_amount` − **mọi** lần chuyển của kiện đó.
- Ngày đến hạn = `delivered_date` + 7 ngày. Tại 30/6, số ngày quá hạn = 30/6 − ngày đến hạn. Kiện đến hạn đúng **hôm nay** chưa quá hạn.
- Chia số tiền còn thiếu: `not_due` (≤ 0 ngày), `overdue_1_7`, `overdue_8_plus`. `overdue_pct` = quá hạn / còn thiếu × 100, 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `carrier` | Đơn vị vận chuyển |
| 2 | `open_amount` | Chưa chuyển (VND) |
| 3 | `not_due` | Chưa đến hạn |
| 4 | `overdue_1_7` | Quá hạn 1 đến 7 ngày |
| 5 | `overdue_8_plus` | Quá hạn từ 8 ngày |
| 6 | `overdue_pct` | % quá hạn |

**Sắp xếp:** `carrier` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| carrier | open_amount | not_due | overdue_1_7 | overdue_8_plus | overdue_pct |
|---|---|---|---|---|---|
| Fast Ship | 4930000 | 750000 | 1760000 | 2420000 | 84.79 |
| Green Go | 3595000 | 620000 | 670000 | 2305000 | 82.75 |
| Star Post | 5165000 | 1100000 | 960000 | 3105000 | 78.7 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
