# Hai cửa hàng có AOV khác nhau thật không? (Welch t-test)

> Chủ đề: **Kiểm định giả thuyết** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Cửa hàng A của **BeanBox** (hư cấu) có vẻ có AOV cao hơn cửa hàng B. Trước khi ai đó sao chép thực đơn của A, hãy kiểm định H0: mean_A = mean_B bằng Welch t-test (không giả định phương sai bằng nhau).

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn |
| `store` | str | `'A'` hoặc `'B'` |
| `amount` | float | Giá trị đơn (nghìn đồng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Với phương sai mẫu s² (n − 1): t = (mean_A − mean_B) / √(s²_A / n_A + s²_B / n_B).
- Bậc tự do Welch: df = (s²_A/n_A + s²_B/n_B)² / ((s²_A/n_A)² / (n_A − 1) + (s²_B/n_B)² / (n_B − 1)).
- `significant` = `'yes'` khi |t| > 1.96 (mức 5% với mẫu lớn), ngược lại `'no'`.
- Làm tròn mean **2**, `t_stat` **3** và `df` **1** chữ số thập phân. Trả về một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `n_a` | Số đơn của A |
| 2 | `n_b` | Số đơn của B |
| 3 | `mean_a` | Mean của A, 2 chữ số |
| 4 | `mean_b` | Mean của B, 2 chữ số |
| 5 | `t_stat` | Thống kê t Welch, 3 chữ số |
| 6 | `df` | Bậc tự do Welch, 1 chữ số |
| 7 | `significant` | `'yes'` hoặc `'no'` |

**Sắp xếp:** một dòng. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| n_a | n_b | mean_a | mean_b | t_stat | df | significant |
|---|---|---|---|---|---|---|
| 24 | 32 | 253.77 | 244.35 | 0.864 | 53.2 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
