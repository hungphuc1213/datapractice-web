# Bao nhiêu ngày thì tiền về?

> Chủ đề: **Thanh toán bảo hiểm và doanh thu** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Doanh thu bệnh viện tăng mỗi tháng mà tài khoản ngân hàng vẫn giậm chân tại chỗ. Hãy tính xem còn bao nhiêu ngày doanh thu đang chờ được thanh toán.

## Dữ liệu

**`months`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | datetime64 | Tháng (dòng chưa sắp xếp) |
| `net_revenue` | int | Doanh thu của tháng (triệu VND) |
| `receivables_end` | int | Khoản phải thu cuối tháng (triệu VND) |
| `cash_collected` | int | Tiền thu được trong tháng (triệu VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(months):
    ...
```

## Yêu cầu

- `days_in_ar` = khoản phải thu cuối tháng / doanh thu trung bình mỗi **ngày lịch** của ba tháng gần nhất (tháng này và hai tháng trước). 1 chữ số, `NaN` cho hai tháng đầu.
- `collection_pct` = tiền đã thu / doanh thu, cả hai cộng dồn từ tháng 1, × 100, 1 chữ số.
- `trend` so `days_in_ar` chưa làm tròn với tháng trước: `slower` khi tăng, `faster` khi không tăng, chuỗi rỗng khi thiếu một trong hai.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | Tháng |
| 2 | `days_in_ar` | Số ngày thu tiền |
| 3 | `collection_pct` | Tỷ lệ đã thu từ tháng 1 |
| 4 | `trend` | Xu hướng |

**Sắp xếp:** `month`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| month | days_in_ar | collection_pct | trend |
|---|---|---|---|
| 2026-01-01 |  | 85.1 |  |
| 2026-02-01 |  | 79.3 |  |
| 2026-03-01 | 46.4 | 77.8 |  |
| 2026-04-01 | 44.5 | 80.6 | faster |
| 2026-05-01 | 49 | 82.5 | slower |
| 2026-06-01 | 67.5 | 81.3 | slower |
| 2026-07-01 | 60.9 | 83.4 | faster |
| 2026-08-01 | 51.3 | 82.7 | faster |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
