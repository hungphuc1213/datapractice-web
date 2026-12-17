# Số thùng và khối lượng tính cước

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập gửi bộ tài liệu in cho học viên. Mỗi lô gửi là một dòng của `shipments`.

## Dữ liệu

**`shipments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `shipment_id` | INTEGER | mã lô hàng |
| `course_kits` | INTEGER | số bộ tài liệu cần gửi (có thể bằng 0) |
| `kits_per_box` | INTEGER | số bộ vừa một thùng |
| `weight_kg` | NUMERIC(6,2) | tổng khối lượng (kg) |

## Yêu cầu

- `boxes`: số thùng cần = course_kits / kits_per_box **làm tròn lên** (13 bộ, 6 bộ/thùng → 3 thùng; 12 → 2; 0 → 0), số nguyên.
- `billable_kg`: `weight_kg` làm tròn **lên** nửa kg gần nhất (2.10 → 2.5; 2.50 → 2.5; 2.51 → 3.0).
- `fill_rate`: course_kits / (boxes × kits_per_box) × 100, làm tròn 1 chữ số; NULL khi boxes = 0.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `shipment_id` | mã lô |
| 2 | `boxes` | số thùng, làm tròn lên |
| 3 | `billable_kg` | khối lượng làm tròn lên 0.5 kg |
| 4 | `fill_rate` | % sức chứa đã dùng, 1 chữ số |

**Sắp xếp:** Theo `shipment_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (10/10 dòng)

| shipment_id | boxes | billable_kg | fill_rate |
|---|---|---|---|
| 1 | 2 | 7.5 | 100 |
| 2 | 3 | 11 | 100 |
| 3 | 6 | 13 | 94.4 |
| 4 | 7 | 15 | 92.9 |
| 5 | 3 | 7 | 94.4 |
| 6 | 4 | 15 | 100 |
| 7 | 3 | 8 | 73.3 |
| 8 | 2 | 8.5 | 95.8 |
| 9 | 2 | 5.5 | 70 |
| 10 | 0 | 0.5 | NULL |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
