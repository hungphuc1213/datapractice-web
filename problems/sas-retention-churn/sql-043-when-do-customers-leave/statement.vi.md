# Khách rời đi vào tháng thứ mấy?

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Retention và churn** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Churn tổng không cho biết khách rời đi lúc nào. Có tài khoản mới dùng hai tháng nên không nói được gì về tháng thứ năm. Hãy lập một bảng survival, mỗi tài khoản chỉ được tính trong khoảng thời gian đã quan sát được.

## Dữ liệu

**`accounts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | TEXT | tài khoản khách hàng |
| `months_paid` | INTEGER | số tháng đã trả tiền (hoặc đến khi rời đi) |
| `status` | TEXT | 'active' hoặc 'churned' (rời đi vào cuối tháng trả tiền cuối cùng) |

## Yêu cầu

- Mỗi số thứ tự tháng từ 1 đến 6 một dòng.
- `at_risk` = số tài khoản đã trả ít nhất `month_no` tháng. `churned` = số tài khoản rời đi vào cuối đúng tháng này.
- `churn_pct` = churned / at_risk × 100, 1 chữ số.
- `survival_pct` = tích của (1 − churned / at_risk) từ tháng 1 đến tháng này × 100, 1 chữ số. Nhân các giá trị chưa làm tròn.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_no` | tháng thứ mấy của thuê bao |
| 2 | `at_risk` | số tài khoản quan sát được trong tháng này |
| 3 | `churned` | số tài khoản rời đi |
| 4 | `churn_pct` | churn rate của tháng |
| 5 | `survival_pct` | tỷ lệ còn là khách hàng |

**Sắp xếp:** Theo `month_no`.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| month_no | at_risk | churned | churn_pct | survival_pct |
|---|---|---|---|---|
| 1 | 64 | 3 | 4.7 | 95.3 |
| 2 | 58 | 5 | 8.6 | 87.1 |
| 3 | 48 | 13 | 27.1 | 63.5 |
| 4 | 32 | 0 | 0 | 63.5 |
| 5 | 28 | 1 | 3.6 | 61.2 |
| 6 | 16 | 1 | 6.3 | 57.4 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
