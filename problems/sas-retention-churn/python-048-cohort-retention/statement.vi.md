# Bảng retention theo cohort

> Chủ đề: **Retention và churn** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Quy trình onboarding được làm lại từ tháng 3. Nếu có tác dụng, khách vào từ tháng 3 trở đi phải ở lại lâu hơn. Hãy so các cohort ở cùng độ tuổi.

## Dữ liệu

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | str | Tài khoản |
| `month` | datetime64 | Tháng trả tiền, từ 01 đến 06/2026 |
| `amount` | int | Số tiền (nghìn VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(payments):
    ...
```

## Yêu cầu

- Cohort của một tài khoản là tháng trả tiền **đầu tiên**. `month_no` 0 là tháng đó, 1 là tháng kế tiếp, cứ thế tiếp tục.
- `paying` = số tài khoản của cohort có trả tiền trong tháng này. Ai bỏ một tháng rồi quay lại thì được tính lại khi trả tiền.
- `retention_pct` = paying / cohort_size × 100, 1 chữ số.
- Chỉ hiện những tháng đã diễn ra (đến 06/2026). Tháng đã diễn ra mà cohort không có ai trả tiền thì ghi 0.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cohort` | Tháng trả tiền đầu tiên |
| 2 | `month_no` | Tuổi theo tháng |
| 3 | `cohort_size` | Số tài khoản ban đầu |
| 4 | `paying` | Số tài khoản trả tiền |
| 5 | `retention_pct` | Retention |

**Sắp xếp:** `cohort`, rồi `month_no`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/20 dòng)

| cohort | month_no | cohort_size | paying | retention_pct |
|---|---|---|---|---|
| 2026-01-01 | 0 | 18 | 18 | 100 |
| 2026-01-01 | 1 | 18 | 11 | 61.1 |
| 2026-01-01 | 2 | 18 | 10 | 55.6 |
| 2026-01-01 | 3 | 18 | 9 | 50 |
| 2026-01-01 | 4 | 18 | 8 | 44.4 |
| 2026-01-01 | 5 | 18 | 8 | 44.4 |
| 2026-02-01 | 0 | 14 | 14 | 100 |
| 2026-02-01 | 1 | 14 | 9 | 64.3 |
| 2026-02-01 | 2 | 14 | 8 | 57.1 |
| 2026-02-01 | 3 | 14 | 7 | 50 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
