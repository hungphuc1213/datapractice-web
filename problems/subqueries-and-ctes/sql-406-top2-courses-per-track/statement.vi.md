# Top 2 khóa học của mỗi mảng (tính cả đồng hạng)

> Chủ đề: **Subquery & CTE** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **LearnLoop**, một sàn khóa học trực tuyến nơi học viên mua các khóa tự học trong năm mảng: Data, Design, Marketing, Coding và Language. Dữ liệu gồm học viên, khóa học và lượt ghi danh (mỗi lượt ghi danh một khóa). Nhóm Merchandising muốn các khóa bán chạy nhất của mỗi mảng cho trang chủ, kèm phần doanh thu mảng mà mỗi khóa mang lại.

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

**`courses`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `course_id` | INTEGER | Mã khóa học (khóa chính) |
| `title` | TEXT | Tên khóa học |
| `track` | TEXT | Mảng học: `'Data'`, `'Design'`, `'Marketing'`, `'Coding'` hoặc `'Language'` |
| `instructor` | TEXT | Tên giảng viên |
| `list_price` | INTEGER | Giá niêm yết hiện tại (USD) |

## Yêu cầu

- Chỉ dùng lượt ghi danh **đã trả tiền** (`status = 'paid'`), kể cả lượt bằng mã quà tặng. Lấy `track`, `title` và `instructor` từ `courses`.
- `revenue` của một khóa = tổng `paid_amount` các lượt ghi danh đã trả tiền của khóa đó. Khóa không có lượt nào đã trả tiền thì không được xếp hạng.
- Trong **mỗi mảng**, xếp hạng khóa bằng **`DENSE_RANK()`** theo `revenue`, cao nhất trước: doanh thu bằng nhau → cùng hạng, và hạng tiếp theo **không** bị bỏ qua (ví dụ 1, 1, 2).
- Giữ mọi khóa có `course_rank <= 2` (một mảng có thể trả về nhiều hơn 2 khóa khi có bằng nhau, hoặc chỉ 1 khóa nếu chỉ có một khóa được xếp hạng).
- `share_pct` = `100 * revenue / track_revenue`, **làm tròn 2 chữ số thập phân**, trong đó `track_revenue` là doanh thu đã trả của **mọi khóa được xếp hạng của mảng** (không chỉ các khóa top).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track` | Mảng |
| 2 | `course_id` | Mã khóa học |
| 3 | `title` | Tên khóa học |
| 4 | `instructor` | Giảng viên |
| 5 | `revenue` | Doanh thu đã trả của khóa |
| 6 | `course_rank` | Hạng từ `DENSE_RANK()` trong mảng |
| 7 | `share_pct` | Tỉ trọng trong doanh thu mảng, theo %, 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| track | course_id | title | instructor | revenue | course_rank | share_pct |
|---|---|---|---|---|---|---|
| Coding | 9 | Git and Terminal Basics | Samir Haddad | 120 | 1 | 68.57 |
| Coding | 10 | JavaScript Mini Projects | Samir Haddad | 55 | 2 | 31.43 |
| Data | 2 | Dashboard Storytelling | Marco Bellini | 300 | 1 | 45.45 |
| Data | 3 | Python for Analysts | Priya Raman | 240 | 2 | 36.36 |
| Design | 4 | Figma Essentials | Lea Dubois | 135 | 1 | 42.86 |
| Design | 5 | Color Theory Lab | Tomas Herrera | 90 | 2 | 28.57 |
| Design | 6 | UX Research Sprint | Lea Dubois | 90 | 2 | 28.57 |
| Marketing | 7 | SEO Playbook | Grace Lim | 85 | 1 | 50.00 |
| Marketing | 8 | Email Funnels | Owen Fitzgerald | 85 | 1 | 50.00 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
