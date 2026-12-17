# Tuổi và thâm niên thành viên

> Khóa: **SQL Fundamentals** · Chủ đề: **Xử lý ngày giờ** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại BrewHub, một chuỗi cà phê giả lập. Đội loyalty phân nhóm thành viên theo tuổi và thời gian tham gia. Ngày tham chiếu cố định: **2026-01-01** (không dùng `CURRENT_DATE`).

## Dữ liệu

**`members`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `member_id` | INTEGER | mã thành viên |
| `full_name` | TEXT | tên thành viên |
| `birth_date` | DATE | ngày sinh |
| `joined_on` | DATE | ngày tham gia chương trình thành viên |

## Yêu cầu

- `age`: tuổi **tròn năm** tính đến 2026-01-01 (sinh ngày 2000-12-31 thì 25 tuổi; sinh 2001-01-02 thì 24 tuổi), số nguyên.
- `age_group`: `'Under 25'` nếu tuổi < 25, `'25-34'` nếu 25 ≤ tuổi ≤ 34, còn lại `'35+'`.
- `days_member`: số ngày từ `joined_on` đến 2026-01-01 (`DATE - DATE`), số nguyên.
- `member_months`: số tháng tham gia tròn tính đến 2026-01-01, số nguyên (ví dụ tham gia 2025-10-15 → 2 tháng).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `member_id` | mã thành viên |
| 2 | `age` | tuổi tròn năm |
| 3 | `age_group` | Under 25 / 25-34 / 35+ |
| 4 | `days_member` | số ngày từ khi tham gia |
| 5 | `member_months` | số tháng tham gia tròn |

**Sắp xếp:** Theo `member_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (15/15 dòng)

| member_id | age | age_group | days_member | member_months |
|---|---|---|---|---|
| 1 | 31 | 25-34 | 1187 | 38 |
| 2 | 45 | 35+ | 754 | 24 |
| 3 | 47 | 35+ | 1198 | 39 |
| 4 | 24 | Under 25 | 1091 | 35 |
| 5 | 19 | Under 25 | 1096 | 36 |
| 6 | 48 | 35+ | 1073 | 35 |
| 7 | 19 | Under 25 | 495 | 16 |
| 8 | 38 | 35+ | 1358 | 44 |
| 9 | 26 | 25-34 | 929 | 30 |
| 10 | 38 | 35+ | 938 | 30 |
| 11 | 28 | 25-34 | 39 | 1 |
| 12 | 28 | 25-34 | 254 | 8 |
| 13 | 20 | Under 25 | 288 | 9 |
| 14 | 19 | Under 25 | 871 | 28 |
| 15 | 36 | 35+ | 1309 | 42 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
