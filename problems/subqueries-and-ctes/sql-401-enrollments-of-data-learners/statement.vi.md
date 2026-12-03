# Mọi lượt ghi danh của học viên mảng Data

> Chủ đề: **Subquery & CTE** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **LearnLoop**, một sàn khóa học trực tuyến nơi học viên mua các khóa tự học trong năm mảng: Data, Design, Marketing, Coding và Language. Dữ liệu gồm học viên, khóa học và lượt ghi danh (mỗi lượt ghi danh một khóa). Nhóm Growth muốn nghiên cứu toàn bộ lịch sử học của những học viên đã trả tiền cho một khóa Data, để xem họ còn học những mảng nào khác.

## Dữ liệu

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

- Tìm các học viên có **ít nhất một lượt ghi danh đã trả tiền** ở mảng `'Data'`.
- Trả về **mọi lượt ghi danh đã trả tiền** của các học viên này, ở mọi mảng (không chỉ các lượt Data).
- Một lượt ghi danh **đã trả tiền** là lượt có `status = 'paid'`. Học viên có mọi lượt Data đều bị hoàn tiền thì **chưa** mua khóa Data.
- Mỗi lượt ghi danh phải xuất hiện **đúng một lần**, kể cả khi học viên mua nhiều khóa Data.
- Lượt ghi danh bằng mã quà tặng (`learner_id` IS NULL) không thuộc về học viên nào và không được trả về.
- Luyện tập: giải bằng `WHERE learner_id IN (subquery)`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `enrollment_id` | Mã ghi danh |
| 2 | `learner_id` | Mã học viên |
| 3 | `track` | Mảng của lượt ghi danh |
| 4 | `paid_amount` | Số tiền đã trả |
| 5 | `enrolled_on` | Ngày ghi danh |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (13/13 dòng)

| enrollment_id | learner_id | track | paid_amount | enrolled_on |
|---|---|---|---|---|
| 101 | 1 | Data | 150 | 2026-01-04 |
| 102 | 1 | Marketing | 50 | 2026-01-09 |
| 109 | 1 | Data | 120 | 2026-02-08 |
| 120 | 1 | Coding | 55 | 2026-03-25 |
| 103 | 2 | Design | 90 | 2026-01-11 |
| 107 | 2 | Data | 60 | 2026-02-02 |
| 115 | 2 | Design | 60 | 2026-03-03 |
| 108 | 5 | Marketing | 50 | 2026-02-05 |
| 114 | 5 | Data | 150 | 2026-03-01 |
| 110 | 6 | Design | 90 | 2026-02-12 |
| 117 | 6 | Data | 60 | 2026-03-10 |
| 112 | 7 | Marketing | 35 | 2026-02-18 |
| 119 | 7 | Data | 120 | 2026-03-18 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
