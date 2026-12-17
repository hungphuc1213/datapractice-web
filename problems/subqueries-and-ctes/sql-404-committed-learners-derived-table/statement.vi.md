# Học viên gắn bó cao (bảng dẫn xuất)

> Chủ đề: **Subquery & CTE** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **LearnLoop**, một sàn khóa học trực tuyến nơi học viên mua các khóa tự học trong năm mảng: Data, Design, Marketing, Coding và Language. Dữ liệu gồm học viên, khóa học và lượt ghi danh (mỗi lượt ghi danh một khóa). Nhóm Community muốn mời các học viên gắn bó vào một câu lạc bộ mentoring riêng. Một học viên gắn bó khi ghi danh thường xuyên **và** đầu tư đủ tiền.

## Dữ liệu

**`learners`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `learner_id` | INTEGER | Mã học viên (khóa chính) |
| `full_name` | TEXT | Họ tên |
| `country_code` | TEXT | Mã quốc gia hai chữ cái, ví dụ `'VN'`, `'SG'` |
| `signup_date` | DATE | Ngày đăng ký tài khoản |

**`enrollments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `enrollment_id` | INTEGER | Mã ghi danh (khóa chính, duy nhất) |
| `learner_id` | INTEGER | Học viên ghi danh (FK → `learners.learner_id`), **NULL khi chỗ học được đổi bằng mã quà tặng** |
| `course_id` | INTEGER | Khóa học (FK → `courses.course_id`) |
| `track` | TEXT | Mảng của khóa học (cùng giá trị với `courses.track`), ví dụ `'Data'`, `'Design'` |
| `paid_amount` | INTEGER | Số tiền đã trả (USD), luôn > 0 (có thể khác `list_price` do coupon hoặc mua theo nhóm) |
| `enrolled_on` | DATE | Ngày ghi danh |
| `status` | TEXT | `'paid'` / `'refunded'` |

## Yêu cầu

- Chỉ dùng lượt ghi danh **đã trả tiền** (`status = 'paid'`) thuộc về một học viên (`learner_id` IS NOT NULL).
- Với mỗi học viên, tính `paid_enrollments` = số lượt ghi danh đã trả tiền và `total_paid` = tổng `paid_amount` của các lượt đó.
- Giữ các học viên có **`paid_enrollments >= 3` AND `total_paid >= 200`** (cả hai biên đều tính).
- Ngưỡng áp dụng cho giá trị **đã tổng hợp**, không phải từng lượt ghi danh (học viên có ba lượt 70 USD vẫn đạt).
- Luyện tập: tổng hợp bên trong một **subquery trong `FROM`** (bảng dẫn xuất), rồi lọc và join `learners` ở truy vấn ngoài để lấy `full_name`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `learner_id` | Mã học viên |
| 2 | `full_name` | Họ tên |
| 3 | `paid_enrollments` | Số lượt ghi danh đã trả tiền |
| 4 | `total_paid` | Tổng số tiền đã trả |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| learner_id | full_name | paid_enrollments | total_paid |
|---|---|---|---|
| 1 | Linh Tran | 4 | 375 |
| 2 | Arjun Mehta | 3 | 210 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
