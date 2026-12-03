# Doanh thu theo tháng của mỗi mảng so với tháng trước

> Chủ đề: **Subquery & CTE** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **LearnLoop**, một sàn khóa học trực tuyến nơi học viên mua các khóa tự học trong năm mảng: Data, Design, Marketing, Coding và Language. Dữ liệu gồm học viên, khóa học và lượt ghi danh (mỗi lượt ghi danh một khóa). Bộ phận Tài chính muốn báo cáo doanh thu tháng theo mảng kèm mức thay đổi so với tháng trước. Tháng không có doanh số vẫn phải xuất hiện (doanh thu 0) để xu hướng không bị hiểu sai.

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

- Chỉ dùng lượt ghi danh **đã trả tiền** (`status = 'paid'`), kể cả lượt bằng mã quà tặng.
- **Mảng**: mọi mảng có ít nhất một lượt ghi danh đã trả tiền.
- **Lịch**: mọi tháng lịch từ tháng của lượt ghi danh đã trả tiền **sớm nhất** đến tháng của lượt **muộn nhất** (trên mọi mảng), không bị khuyết tháng nào.
- Trả về một dòng cho **mỗi mảng × mỗi tháng lịch**. `revenue` = tổng `paid_amount` của các lượt ghi danh đã trả tiền của mảng đó trong tháng đó, **0** nếu không có.
- `prev_month_revenue` = `revenue` của cùng mảng ở **tháng lịch liền trước**; NULL với tháng lịch đầu tiên.
- `mom_change` = `revenue - prev_month_revenue` (NULL khi `prev_month_revenue` là NULL).
- `month` là TEXT định dạng `'YYYY-MM'`, ví dụ `'2026-01'`.
- PostgreSQL hữu ích: `DATE_TRUNC('month', d)::date`, `generate_series(start, stop, INTERVAL '1 month')`, `TO_CHAR(d, 'YYYY-MM')`, `LAG(x) OVER (PARTITION BY ... ORDER BY ...)`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track` | Mảng |
| 2 | `month` | Tháng, `'YYYY-MM'` |
| 3 | `revenue` | Doanh thu đã trả của tháng (0 nếu không có) |
| 4 | `prev_month_revenue` | Doanh thu của tháng lịch liền trước, NULL với tháng đầu tiên |
| 5 | `mom_change` | `revenue - prev_month_revenue` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| track | month | revenue | prev_month_revenue | mom_change |
|---|---|---|---|---|
| Coding | 2026-01 | 40 | NULL | NULL |
| Coding | 2026-02 | 0 | 40 | -40 |
| Coding | 2026-03 | 135 | 0 | 135 |
| Data | 2026-01 | 150 | NULL | NULL |
| Data | 2026-02 | 180 | 150 | 30 |
| Data | 2026-03 | 330 | 180 | 150 |
| Design | 2026-01 | 120 | NULL | NULL |
| Design | 2026-02 | 135 | 120 | 15 |
| Design | 2026-03 | 60 | 135 | -75 |
| Marketing | 2026-01 | 50 | NULL | NULL |
| Marketing | 2026-02 | 85 | 50 | 35 |
| Marketing | 2026-03 | 35 | 85 | -50 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
