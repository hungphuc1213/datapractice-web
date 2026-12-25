# Tiền xuất hóa đơn chưa phải doanh thu

> Chủ đề: **Doanh thu thuê bao và MRR** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Tháng 1 có vài khách trả trước cả năm và biểu đồ bán hàng tăng vọt. Kế toán mỗi tháng chỉ ghi nhận một phần mười hai. Hãy lập bảng giải thích sự khác nhau.

## Dữ liệu

**`invoices`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `invoice_id` | str | Hóa đơn |
| `period_start` | datetime64 | Ngày đầu của kỳ được trả tiền, cũng là ngày xuất hóa đơn |
| `months_covered` | int | 1, 3 hoặc 12 tháng |
| `amount` | int | Giá trị hóa đơn (nghìn VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(invoices):
    ...
```

## Yêu cầu

- Mỗi tháng từ 01 đến 06/2026 một dòng.
- `billed` = tổng giá trị hóa đơn bắt đầu trong tháng này.
- `revenue` = Σ `amount` / `months_covered` của mọi hóa đơn có bao gồm tháng này, kể cả hóa đơn từ năm 2025.
- `deferred_end` = phần của các hóa đơn đã xuất đến lúc đó nhưng thuộc về những tháng **sau**. Mọi số tiền lấy 0 chữ số thập phân.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | Ngày đầu tháng |
| 2 | `billed` | Số tiền xuất hóa đơn trong tháng |
| 3 | `revenue` | Doanh thu của tháng |
| 4 | `deferred_end` | Doanh thu chưa thực hiện cuối tháng |

**Sắp xếp:** `month`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| month | billed | revenue | deferred_end |
|---|---|---|---|
| 2026-01-01 | 22440 | 9420 | 23100 |
| 2026-02-01 | 6180 | 10080 | 19200 |
| 2026-03-01 | 50400 | 10800 | 58800 |
| 2026-04-01 | 1980 | 8940 | 51840 |
| 2026-05-01 | 37500 | 14640 | 74700 |
| 2026-06-01 | 4560 | 13320 | 65940 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
