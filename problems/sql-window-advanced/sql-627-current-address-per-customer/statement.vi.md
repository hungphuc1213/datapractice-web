# Địa chỉ hiện tại của mỗi khách

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FreshBox, một công ty giao bộ nguyên liệu nấu ăn giả lập có bếp ở nhiều thành phố. Mỗi lần đổi địa chỉ được lưu thành một dòng mới của `address_changes`; app giao hàng cần địa chỉ **hiện tại**.

## Dữ liệu

**`address_changes`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `change_id` | INTEGER | mã lần thay đổi (tăng dần theo mỗi lần đổi) |
| `customer_id` | INTEGER | khách hàng |
| `address` | TEXT | địa chỉ giao hàng |
| `updated_at` | TIMESTAMP | thời điểm thay đổi (hai lần đổi có thể cùng thời điểm) |

## Yêu cầu

- Địa chỉ hiện tại của khách là lần đổi có `updated_at` muộn nhất; khi hai lần đổi cùng thời điểm đó, lần có `change_id` lớn hơn được chọn.
- Đúng một dòng cho mỗi khách. `changes`: số dòng của khách đó.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | mã khách |
| 2 | `address` | địa chỉ hiện tại |
| 3 | `updated_at` | thời điểm của lần đổi đó |
| 4 | `changes` | số lần đổi |

**Sắp xếp:** Theo `customer_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| customer_id | address | updated_at | changes |
|---|---|---|---|
| 1 | 45 Tran Hung Dao | 2025-07-24 15:00:00 | 4 |
| 2 | 88 Hai Ba Trung | 2025-02-08 19:00:00 | 4 |
| 3 | 21 Pasteur | 2026-02-01 12:00:00 | 4 |
| 4 | 21 Pasteur | 2025-11-09 09:00:00 | 4 |
| 5 | 12 Le Loi | 2025-06-13 17:00:00 | 4 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
