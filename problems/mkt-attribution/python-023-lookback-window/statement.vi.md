# Lookback window quyết định bao nhiêu?

> Chủ đề: **Attribution và incrementality** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Một công cụ dùng window 7 ngày, công cụ khác 30 ngày. Trước khi các team tranh cãi về kênh, hãy cho thấy kết quả last click thay đổi thế nào chỉ vì window.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | int | Khách hàng (mỗi khách một đơn) |
| `ordered_at` | datetime64 | Thời điểm đặt |

**`touches`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | int | Khách hàng |
| `channel` | str | Kênh |
| `touched_at` | datetime64 | Lần tiếp xúc, luôn trước khi đặt |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders, touches):
    ...
```

## Yêu cầu

- Với mỗi window (7 và 30 ngày), đơn thuộc về kênh của lần tiếp xúc **cuối cùng** không quá số ngày đó.
- Đơn không có tiếp xúc trong window thuộc `Direct`.
- Hai cột đều cộng lại bằng số đơn. `change` = `orders_30d` − `orders_7d`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh hoặc Direct |
| 2 | `orders_7d` | Số đơn với 7 ngày |
| 3 | `orders_30d` | Số đơn với 30 ngày |
| 4 | `change` | Chênh lệch |

**Sắp xếp:** `channel` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| channel | orders_7d | orders_30d | change |
|---|---|---|---|
| Direct | 16 | 12 | -4 |
| E-mail | 13 | 14 | 1 |
| Search | 14 | 14 | 0 |
| Video | 0 | 3 | 3 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
