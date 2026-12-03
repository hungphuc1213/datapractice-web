# Học viên chưa từng trả tiền khóa Design

> Chủ đề: **Subquery & CTE** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **LearnLoop**, một sàn khóa học trực tuyến nơi học viên mua các khóa tự học trong năm mảng: Data, Design, Marketing, Coding và Language. Dữ liệu gồm học viên, khóa học và lượt ghi danh (mỗi lượt ghi danh một khóa). Khoa Design sắp mở một buổi học thử miễn phí cho những học viên chưa từng trả tiền cho bất cứ khóa nào ở mảng `'Design'`.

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

- Liệt kê mọi học viên trong `learners` **không có lượt ghi danh đã trả tiền nào** ở mảng `'Design'`.
- Một lượt ghi danh **đã trả tiền** là lượt có `status = 'paid'`.
- Học viên **chưa ghi danh khóa nào** thì chưa từng trả tiền cho Design → phải xuất hiện.
- Học viên có các lượt Design **đều bị hoàn tiền** thì chưa từng trả tiền cho Design → phải xuất hiện.
- Lưu ý: `enrollments.learner_id` có thể NULL (chỗ học bằng mã quà tặng). Lượt ghi danh bằng mã quà tặng không thuộc về học viên nào.
- Luyện tập: giải bằng `NOT EXISTS` (hãy nghĩ xem `NOT IN` làm gì khi subquery trả về một giá trị NULL).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `learner_id` | Mã học viên |
| 2 | `full_name` | Họ tên |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| learner_id | full_name |
|---|---|
| 1 | Linh Tran |
| 5 | Maya Santos |
| 7 | Chloe Tan |
| 8 | Putri Wulandari |
| 9 | Niran Chaiyaporn |
| 10 | Duc Pham |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
