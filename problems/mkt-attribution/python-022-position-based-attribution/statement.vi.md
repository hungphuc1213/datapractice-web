# Attribution theo vị trí (40/20/40)

> Chủ đề: **Attribution và incrementality** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Last click bỏ qua phần đầu hành trình, linear đánh giá quá cao phần giữa. Team thống nhất một cách dung hòa: 40% cho lần tiếp xúc đầu, 40% cho lần cuối, 20% cho mọi thứ ở giữa.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn hàng |
| `amount` | int | Giá trị đơn (VND) |

**`touches`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn tương ứng (đã ghép sẵn) |
| `channel` | str | Kênh |
| `touched_at` | datetime64 | Thời điểm (dòng chưa sắp xếp) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders, touches):
    ...
```

## Yêu cầu

- Từ 3 lần tiếp xúc: lần đầu 40%, lần cuối 40%, 20% còn lại chia đều cho các lần ở giữa.
- 2 lần: mỗi lần 50%. 1 lần: 100%.
- `revenue` 0 chữ số; `share_pct` = tỷ trọng trong tổng doanh thu, 2 chữ số, tính từ giá trị chưa làm tròn.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `touches` | Số lần tiếp xúc |
| 3 | `revenue` | Doanh thu được ghi |
| 4 | `share_pct` | Tỷ trọng doanh thu |

**Sắp xếp:** `channel` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| channel | touches | revenue | share_pct |
|---|---|---|---|
| E-mail | 12 | 872800 | 10.38 |
| Search | 11 | 1290400 | 15.34 |
| Social | 16 | 2932000 | 34.85 |
| Video | 13 | 3316800 | 39.43 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
