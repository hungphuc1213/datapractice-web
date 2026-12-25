# Bung BOM bằng truy vấn đệ quy

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Chi phí, BOM và yield** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Phòng mua hàng cần số linh kiện thô cho hai đơn hàng. BOM có nhiều cấp, và bu lông được dùng ở nhiều chỗ.

## Dữ liệu

**`bom`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `parent` | TEXT | sản phẩm hoặc cụm lắp ráp |
| `component` | TEXT | linh kiện bên trong |
| `quantity` | INTEGER | số lượng cho mỗi parent |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product` | TEXT | loại xe |
| `quantity` | INTEGER | số xe được đặt |

## Yêu cầu

- Đi theo BOM đến cấp thấp nhất và **nhân** số lượng trên đường đi.
- Chỉ trả về linh kiện mua ngoài: những thứ không còn là parent (không có Wheel, Hub, Frame hay Box).
- Mỗi linh kiện một dòng, tổng của cả hai đơn và mọi vị trí sử dụng.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `component` | linh kiện mua ngoài |
| 2 | `needed` | số lượng cần |

**Sắp xếp:** Theo `component` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| component | needed |
|---|---|
| Bearing | 1740 |
| Bolt | 7970 |
| Panel | 850 |
| Rim | 870 |
| Spoke | 27840 |
| Tube | 2800 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
