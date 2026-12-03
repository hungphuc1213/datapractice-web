# Chi-square: kênh và phương thức thanh toán có liên quan không?

> Chủ đề: **Kiểm định giả thuyết** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **PayLink** (hư cấu). Team sản phẩm muốn đẩy ví ở một kênh và hỏi cơ cấu phương thức thanh toán có thực sự khác nhau giữa các kênh, hay chỉ là nhiễu.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn |
| `channel` | str | Kênh bán |
| `payment` | str | Phương thức thanh toán |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Dựng bảng chéo kênh × phương thức (số đếm quan sát O).
- Số đếm kỳ vọng mỗi ô E = tổng dòng × tổng cột / tổng chung.
- `chi2` = Σ (O − E)² / E, **3 chữ số**; `df` = (số dòng − 1) × (số cột − 1).
- `critical_value` = giá trị tới hạn 5% ứng với df, lấy từ bảng: df 1 → 3.841, df 2 → 5.991, df 3 → 7.815, df 4 → 9.488, df 5 → 11.07, df 6 → 12.592, df 8 → 15.507, df 9 → 16.919.
- `related` = `'yes'` nếu chi2 > critical_value, ngược lại `'no'`. Trả về **một dòng**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `chi2` | Thống kê chi-square |
| 2 | `df` | Bậc tự do |
| 3 | `critical_value` | Giá trị tới hạn 5% |
| 4 | `related` | 'yes' hoặc 'no' |

**Sắp xếp:** Một dòng. Thứ tự dòng không được chấm.

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| chi2 | df | critical_value | related |
|---|---|---|---|
| 14.57 | 2 | 5.991 | yes |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
