# A/B test: uplift và z-test hai tỷ lệ

> Chủ đề: **A/B testing ứng dụng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**PayLite** (hư cấu) thử nghiệm trang thanh toán mới (B) so với trang hiện tại (A). Hãy báo cáo tỷ lệ chuyển đổi, uplift tương đối và z-test hai tỷ lệ.

## Dữ liệu

**`ab_users`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Mã người dùng |
| `variant` | str | `'A'` (đối chứng) hoặc `'B'` (trang thanh toán mới) |
| `converted` | int | 1 nếu người dùng đã thanh toán, ngược lại 0 |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(ab_users):
    ...
```

## Yêu cầu

- `cr_a`, `cr_b` = số người chuyển đổi / số người dùng của từng biến thể.
- `uplift_pct` = (cr_b / cr_a − 1) × 100 (uplift tương đối, không phải điểm phần trăm).
- z = (cr_b − cr_a) / √(p̂ (1 − p̂) (1/n_A + 1/n_B)) với tỷ lệ **gộp** p̂ = tổng chuyển đổi / tổng người dùng.
- `significant` = `'yes'` khi |z| > 1.96. Làm tròn tỷ lệ **4**, uplift **2**, z **3** chữ số thập phân.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `users_a` | Số người dùng nhóm A |
| 2 | `users_b` | Số người dùng nhóm B |
| 3 | `cr_a` | Tỷ lệ chuyển đổi của A, 4 chữ số |
| 4 | `cr_b` | Tỷ lệ chuyển đổi của B, 4 chữ số |
| 5 | `uplift_pct` | Uplift tương đối của B so với A (%), 2 chữ số |
| 6 | `z_stat` | Thống kê z hai tỷ lệ (gộp), 3 chữ số |
| 7 | `significant` | `'yes'` hoặc `'no'` |

**Sắp xếp:** một dòng. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| users_a | users_b | cr_a | cr_b | uplift_pct | z_stat | significant |
|---|---|---|---|---|---|---|
| 374 | 326 | 0.0695 | 0.1104 | 58.85 | 1.9 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
