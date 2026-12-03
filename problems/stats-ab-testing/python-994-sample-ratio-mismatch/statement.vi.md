# Sample Ratio Mismatch: phân chia 50/50 có bị lỗi không?

> Chủ đề: **A/B testing ứng dụng** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Fluentio** (hư cấu). Mọi thí nghiệm được thiết kế chia 50/50. Nếu số người dùng chênh lệch quá nhiều, người dùng đã bị mất hoặc chia sai và không thể tin kết quả. Hãy kiểm tra từng thí nghiệm trước khi đọc metric.

## Dữ liệu

**`experiments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `experiment` | str | Mã thí nghiệm |
| `users_a` | int | Số người dùng nhóm A |
| `users_b` | int | Số người dùng nhóm B |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(experiments):
    ...
```

## Yêu cầu

- Giữ các cột đầu vào và thêm ba cột.
- `share_a_pct` = users_a / (users_a + users_b) × 100, **2 chữ số**.
- Số kỳ vọng mỗi nhóm E = tổng / 2; `chi2` = Σ (O − E)² / E trên hai nhóm, **3 chữ số**.
- `srm` = `'yes'` nếu chi2 > **3.841** (giá trị tới hạn 5%, df = 1), ngược lại `'no'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `experiment` | Thí nghiệm |
| 2 | `users_a` | Người dùng A |
| 3 | `users_b` | Người dùng B |
| 4 | `share_a_pct` | Tỷ trọng nhóm A (%) |
| 5 | `chi2` | Thống kê chi-square |
| 6 | `srm` | 'yes' = lệch tỷ lệ |

**Sắp xếp:** `experiment` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| experiment | users_a | users_b | share_a_pct | chi2 | srm |
|---|---|---|---|---|---|
| EXP-101 | 8736 | 8744 | 49.98 | 0.004 | no |
| EXP-102 | 11537 | 11212 | 50.71 | 4.643 | yes |
| EXP-103 | 6317 | 6033 | 51.15 | 6.531 | yes |
| EXP-104 | 5403 | 5521 | 49.46 | 1.275 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
