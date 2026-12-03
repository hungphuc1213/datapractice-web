# Mỗi nhóm A/B cần bao nhiêu người dùng?

> Chủ đề: **A/B testing ứng dụng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopNest** (hư cấu). Trước khi chạy, mọi A/B test cần cỡ mẫu và thời gian dự kiến, để không ai dừng thí nghiệm sớm chỉ vì 'trông có vẻ có ý nghĩa'.

## Dữ liệu

**`experiments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `experiment` | str | Thí nghiệm |
| `baseline_rate` | float | Conversion hiện tại (p1) |
| `relative_mde` | float | Mức tăng tương đối nhỏ nhất cần phát hiện (vd. 0.1 = +10%) |
| `daily_users` | int | Số người dùng vào thí nghiệm mỗi ngày (cả hai nhóm) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(experiments):
    ...
```

## Yêu cầu

- Tỷ lệ mục tiêu p2 = baseline_rate × (1 + relative_mde); MDE = p2 − p1.
- Dùng α = 5% hai phía và power 80%: z_α/2 = 1.96, z_β = 0.8416.
- `n_per_group` = ceil((1.96 + 0.8416)² × (p1(1 − p1) + p2(1 − p2)) / MDE²).
- `total_users` = 2 × n_per_group; `days_needed` = ceil(total_users / daily_users).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `experiment` | Thí nghiệm |
| 2 | `n_per_group` | Số người dùng cần cho mỗi nhóm |
| 3 | `total_users` | Tổng người dùng hai nhóm |
| 4 | `days_needed` | Số ngày cần chạy |

**Sắp xếp:** `days_needed` cao → thấp, rồi `experiment` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| experiment | n_per_group | total_users | days_needed |
|---|---|---|---|
| Free-ship banner | 31232 | 62464 | 6 |
| One-tap login | 24191 | 48382 | 5 |
| New checkout | 2940 | 5880 | 1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
