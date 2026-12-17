# Nhà cung cấp lớn ngoài vùng Coastal

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `suppliers` liệt kê các công ty có thể sản xuất hàng nhãn riêng cho PawPantry. Nhóm thu mua đã làm việc với nhiều nhà cung cấp ở vùng Coastal. Để phân tán rủi ro, họ muốn danh sách rút gọn các nhà cung cấp lớn ở các vùng khác.

## Dữ liệu

**`suppliers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `supplier_id` | INTEGER | Mã nhà cung cấp (khóa chính, duy nhất) |
| `supplier_name` | TEXT | Tên công ty nhà cung cấp |
| `city` | TEXT | Thành phố đặt kho chính của nhà cung cấp |
| `region` | TEXT | Vùng kinh doanh: `'North'`, `'South'`, `'Central'`, `'Coastal'` hoặc `'West'` (không bao giờ NULL) |
| `founded_year` | INTEGER | Năm thành lập nhà cung cấp |
| `employees` | INTEGER | Số nhân viên, có thể NULL (không rõ) |

## Yêu cầu

- Trả về các nhà cung cấp có `employees` **lớn hơn hẳn 200** (đúng 200 là **chưa** đủ)
- **và** `region` **không phải** `'Coastal'`.
- Nhà cung cấp không rõ số nhân viên (NULL) không được coi là lớn và không được xuất hiện.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `supplier_id` | Mã nhà cung cấp |
| 2 | `supplier_name` | Tên nhà cung cấp |
| 3 | `region` | Vùng |
| 4 | `employees` | Số nhân viên |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| supplier_id | supplier_name | region | employees |
|---|---|---|---|
| 1 | Barkwell Foods | Central | 420 |
| 6 | Ridgeway Kennels Supply | Central | 230 |
| 8 | Northpine Grooming | North | 1200 |
| 11 | Oakhollow Toys | West | 201 |

## Ghi chú

- Trong SQL, `<>` (hoặc `!=`) nghĩa là *khác*.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
