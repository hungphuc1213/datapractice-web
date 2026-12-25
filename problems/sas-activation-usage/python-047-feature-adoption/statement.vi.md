# Đo feature adoption cho công bằng

> Chủ đề: **Activation và mức độ sử dụng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Automation có ít khách dùng nên có người muốn bỏ. Nhưng chỉ gói Business mới có tính năng này. Hãy đo từng tính năng trên những tài khoản được phép dùng nó.

## Dữ liệu

**`accounts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | str | Tài khoản |
| `plan` | str | Gói |

**`plan_features`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `plan` | str | Gói |
| `feature` | str | Tính năng có trong gói |

**`usage`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | str | Tài khoản |
| `feature` | str | Tính năng |
| `used_on` | datetime64 | Ngày trong tháng 6/2026 (một ngày có thể xuất hiện hai lần) |
| `times` | int | Số lần dùng |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(accounts, plan_features, usage):
    ...
```

## Yêu cầu

- `eligible` = số tài khoản có gói bao gồm tính năng. `adopters` = số tài khoản eligible đã dùng ít nhất một lần. Lượt dùng thử tính năng ngoài gói không được tính.
- `adoption_pct` = adopters / eligible × 100, 1 chữ số.
- `avg_days_used` = số **ngày khác nhau** trung bình của mỗi adopter, 2 chữ số.
- `regular_pct` = số tài khoản dùng từ 3 ngày khác nhau trở lên / eligible × 100, 1 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `feature` | Tính năng |
| 2 | `eligible` | Số tài khoản được dùng |
| 3 | `adopters` | Số tài khoản đã dùng |
| 4 | `adoption_pct` | Tỷ lệ adoption |
| 5 | `avg_days_used` | Số ngày mỗi adopter |
| 6 | `regular_pct` | Tỷ lệ dùng thường xuyên |

**Sắp xếp:** `adoption_pct` giảm dần, rồi `feature`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| feature | eligible | adopters | adoption_pct | avg_days_used | regular_pct |
|---|---|---|---|---|---|
| Board | 38 | 34 | 89.5 | 3.09 | 55.3 |
| Automation | 6 | 3 | 50 | 4.33 | 50 |
| Calendar | 24 | 10 | 41.7 | 2.7 | 16.7 |
| Reports | 24 | 10 | 41.7 | 3.2 | 25 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
