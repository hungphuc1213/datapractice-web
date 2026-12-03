# Sai số chuẩn và khoảng tin cậy 95% của AOV

> Chủ đề: **Chọn mẫu & ước lượng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**BeanBox** (hư cấu) lấy mẫu một số đơn giao hàng của tháng trước. Hãy báo cáo giá trị đơn trung bình (AOV) kèm độ bất định: sai số chuẩn và khoảng tin cậy 95%.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn |
| `amount` | float | Giá trị đơn (nghìn đồng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- `sd` = độ lệch chuẩn mẫu (n − 1); `se` = sd / √n.
- Khoảng tin cậy 95% = mean ± 1.96 × se (dùng giá trị chưa làm tròn).
- Làm tròn `mean`, `sd`, `se`, `ci_low`, `ci_high` **2 chữ số thập phân**. Trả về một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `n` | Số đơn |
| 2 | `mean` | Giá trị đơn trung bình, 2 chữ số |
| 3 | `sd` | Độ lệch chuẩn mẫu, 2 chữ số |
| 4 | `se` | Sai số chuẩn của mean, 2 chữ số |
| 5 | `ci_low` | Cận dưới khoảng tin cậy 95%, 2 chữ số |
| 6 | `ci_high` | Cận trên khoảng tin cậy 95%, 2 chữ số |

**Sắp xếp:** một dòng. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| n | mean | sd | se | ci_low | ci_high |
|---|---|---|---|---|---|
| 30 | 296.19 | 138.92 | 25.36 | 246.47 | 345.9 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
