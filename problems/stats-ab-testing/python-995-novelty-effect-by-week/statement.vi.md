# Novelty effect: uplift có giảm dần theo từng tuần không?

> Chủ đề: **A/B testing ứng dụng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopHub** (hư cấu). Trang chủ mới thắng thí nghiệm, nhưng người dùng thường bấm vào thiết kế mới chỉ vì nó mới. Hãy so sánh uplift theo từng tuần trước khi rollout.

## Dữ liệu

**`daily`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `date` | datetime64 | Ngày |
| `week` | int | Tuần của thí nghiệm (1 = đầu tiên) |
| `variant` | str | 'A' hoặc 'B' |
| `users` | int | Số người dùng trong ngày |
| `conversions` | int | Số chuyển đổi trong ngày |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily):
    ...
```

## Yêu cầu

- Mỗi `week` một dòng.
- Gộp các ngày trước: tỷ lệ chuyển đổi của một biến thể trong tuần = Σ conversions / Σ users.
- `cr_a_pct`, `cr_b_pct` = các tỷ lệ đó theo %, **3 chữ số**.
- `uplift_pct` = (cr_B / cr_A − 1) × 100 tính từ tỷ lệ chưa làm tròn, **1 chữ số**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `week` | Tuần |
| 2 | `cr_a_pct` | Chuyển đổi A (%) |
| 3 | `cr_b_pct` | Chuyển đổi B (%) |
| 4 | `uplift_pct` | Uplift tương đối (%) |

**Sắp xếp:** `week` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| week | cr_a_pct | cr_b_pct | uplift_pct |
|---|---|---|---|
| 1 | 3.741 | 4.874 | 30.3 |
| 2 | 3.871 | 4.25 | 9.8 |
| 3 | 3.837 | 4.127 | 7.6 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
