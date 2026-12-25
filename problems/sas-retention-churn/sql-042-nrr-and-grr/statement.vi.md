# Net và gross revenue retention

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Retention và churn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Một nhà đầu tư hỏi: nếu hôm nay ngừng bán cho khách mới, doanh thu sẽ tăng hay giảm? Hãy trả lời bằng nhóm khách của một năm trước.

## Dữ liệu

**`account_mrr`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | DATE | 2025-06-01 hoặc 2026-06-01 |
| `account` | TEXT | tài khoản khách hàng |
| `segment` | TEXT | phân khúc khách hàng |
| `mrr` | INTEGER | MRR trong tháng (nghìn VND); không có dòng khi tài khoản không trả tiền |

## Yêu cầu

- Nhóm gốc: các tài khoản có MRR trong tháng 6/2025. Tài khoản tham gia sau đó **không** được tính.
- `logo_retention_pct` = số tài khoản trong nhóm còn trả tiền vào tháng 6/2026 / số tài khoản của nhóm × 100.
- `nrr_pct` = MRR của nhóm vào tháng 6/2026 / MRR của nhóm vào tháng 6/2025 × 100.
- `grr_pct`: tính tương tự, nhưng mỗi tài khoản chỉ được tính tối đa bằng MRR tháng 6/2025 của nó. Mọi tỷ lệ lấy 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `segment` | phân khúc |
| 2 | `accounts` | số tài khoản trong nhóm gốc |
| 3 | `logo_retention_pct` | tỷ lệ khách giữ được |
| 4 | `grr_pct` | gross revenue retention |
| 5 | `nrr_pct` | net revenue retention |

**Sắp xếp:** Theo `segment` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| segment | accounts | logo_retention_pct | grr_pct | nrr_pct |
|---|---|---|---|---|
| Enterprise | 6 | 66.7 | 80.1 | 90.3 |
| Mid-market | 6 | 66.7 | 58 | 66.2 |
| Small business | 20 | 60 | 59.2 | 71.2 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
