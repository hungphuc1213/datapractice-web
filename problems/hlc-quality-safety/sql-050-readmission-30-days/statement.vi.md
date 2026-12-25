# Tái nhập viện trong vòng 30 ngày

> Khóa: **Healthcare Analytics** · Chủ đề: **Chất lượng và an toàn người bệnh** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Bệnh nhân quay lại ngay sau khi xuất viện có thể đã được cho về quá sớm. Dữ liệu dừng ở 30/6/2026, nên những ca xuất viện cuối cùng chưa thể kết luận.

## Dữ liệu

**`stays`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `stay_id` | INTEGER | đợt nằm viện |
| `patient_id` | TEXT | bệnh nhân (mã giả danh) |
| `department` | TEXT | khoa |
| `admitted_on` | DATE | ngày nhập viện |
| `discharged_on` | DATE | ngày xuất viện |
| `planned` | TEXT | 'yes' khi đợt nhập viện đã hẹn trước |
| `died` | TEXT | 'yes' khi bệnh nhân tử vong trong đợt nằm viện |

## Yêu cầu

- Đợt nằm viện gốc: xuất viện từ 2026-01-01 đến **2026-05-31** và bệnh nhân còn sống khi rời viện.
- Tái nhập viện = cùng bệnh nhân có một đợt nhập viện **không hẹn trước** trong vòng 1 đến 30 ngày sau khi xuất viện, ở **bất kỳ** khoa nào.
- Ca tái nhập viện được tính cho khoa đã **cho xuất viện**. `readmission_pct` lấy 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `department` | khoa cho xuất viện |
| 2 | `discharges` | số đợt nằm viện gốc |
| 3 | `readmitted` | số đợt có tái nhập viện |
| 4 | `readmission_pct` | tỷ lệ tái nhập viện 30 ngày |

**Sắp xếp:** Theo `department` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| department | discharges | readmitted | readmission_pct |
|---|---|---|---|
| Cardiology | 34 | 10 | 29.4 |
| Internal | 37 | 3 | 8.1 |
| Surgery | 22 | 2 | 9.1 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
