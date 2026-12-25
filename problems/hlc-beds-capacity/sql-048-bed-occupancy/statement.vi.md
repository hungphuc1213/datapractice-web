# Công suất giường tháng 6

> Khóa: **Healthcare Analytics** · Chủ đề: **Giường bệnh và số ngày nằm viện** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Một khoa thật sự đầy hay chỉ có cảm giác như vậy? Nhiều bệnh nhân nhập viện từ tháng 5, có người sang tháng 7 vẫn còn nằm. Chỉ những đêm trong tháng 6 mới được tính.

## Dữ liệu

**`stays`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `stay_id` | INTEGER | đợt nằm viện |
| `ward` | TEXT | khoa |
| `admitted_on` | DATE | ngày nhập viện |
| `discharged_on` | DATE | ngày xuất viện, NULL khi bệnh nhân còn nằm |

**`wards`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `ward` | TEXT | khoa |
| `beds` | INTEGER | số giường |

## Yêu cầu

- `patient_days` = số đêm nằm viện từ đêm 1/6 đến đêm 30/6/2026. Ngày nhập viện được tính, ngày xuất viện thì không.
- Cắt bỏ phần nằm trước tháng 6 hoặc sau tháng 6. Đợt nằm viện chưa có ngày xuất viện thì kéo dài qua tháng 6.
- `avg_census` = patient_days / 30. `occupancy_pct` = patient_days / (số giường × 30) × 100. Cả hai lấy 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `ward` | khoa |
| 2 | `beds` | số giường |
| 3 | `patient_days` | số đêm trong tháng 6 |
| 4 | `avg_census` | số bệnh nhân trung bình mỗi đêm |
| 5 | `occupancy_pct` | công suất giường |

**Sắp xếp:** Theo `occupancy_pct` giảm dần, rồi `ward`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| ward | beds | patient_days | avg_census | occupancy_pct |
|---|---|---|---|---|
| ICU | 8 | 224 | 7.5 | 93.3 |
| Internal | 24 | 635 | 21.2 | 88.2 |
| Surgery | 20 | 477 | 15.9 | 79.5 |
| Maternity | 14 | 161 | 5.4 | 38.3 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
