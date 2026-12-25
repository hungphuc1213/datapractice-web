# Số sản phẩm trên mỗi khách hàng

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Ngân hàng kiếm tiền thế nào** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Khách dùng ba sản phẩm hiếm khi rời ngân hàng. Ban lãnh đạo theo dõi tỷ lệ bán chéo của từng phân khúc.

## Dữ liệu

**`customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | INTEGER | khách hàng |
| `segment` | TEXT | phân khúc |

**`accounts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account_id` | INTEGER | tài khoản |
| `customer_id` | INTEGER | chủ tài khoản |
| `product` | TEXT | 'current', 'card', 'loan' hoặc 'savings'; một khách có thể có nhiều tài khoản cùng loại |
| `status` | TEXT | 'active' hoặc 'closed' |

## Yêu cầu

- Đếm số sản phẩm **khác nhau** có ít nhất một tài khoản `active`. Hai thẻ vẫn là một sản phẩm.
- `products_per_customer` = trung bình trên **mọi** khách của phân khúc, 2 chữ số; khách không có sản phẩm tính là 0.
- `multi_product_pct` = tỷ lệ khách có từ 2 sản phẩm, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `segment` | phân khúc |
| 2 | `customers` | số khách |
| 3 | `products_per_customer` | số sản phẩm trung bình |
| 4 | `multi_product_pct` | % có từ 2 sản phẩm |

**Sắp xếp:** Theo `segment` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| segment | customers | products_per_customer | multi_product_pct |
|---|---|---|---|
| Affluent | 9 | 1.56 | 66.67 |
| Mass | 8 | 1.38 | 50 |
| Student | 10 | 1.8 | 80 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
