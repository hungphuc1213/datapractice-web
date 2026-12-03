# Tỉ trọng của mỗi lượt ghi danh trong mảng

> Chủ đề: **Subquery & CTE** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **LearnLoop**, một sàn khóa học trực tuyến nơi học viên mua các khóa tự học trong năm mảng: Data, Design, Marketing, Coding và Language. Dữ liệu gồm học viên, khóa học và lượt ghi danh (mỗi lượt ghi danh một khóa). Các trưởng mảng muốn thấy, bên cạnh mỗi lượt ghi danh, khoản thanh toán đó lớn cỡ nào so với tổng doanh thu của mảng.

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

- Chỉ dùng lượt ghi danh **đã trả tiền** (`status = 'paid'`), kể cả lượt bằng mã quà tặng (`learner_id` IS NULL).
- Với mỗi lượt ghi danh đã trả tiền, tính `track_total` = tổng `paid_amount` của **mọi lượt ghi danh đã trả tiền trong cùng mảng**.
- `pct_of_track` = `100 * paid_amount / track_total`, **làm tròn 2 chữ số thập phân** (ví dụ `33.33`). Cẩn thận với phép chia số nguyên.
- Lượt ghi danh bị hoàn tiền không được trả về và không được tính vào `track_total`.
- Luyện tập: tính `track_total` bằng một subquery (tương quan) trong danh sách `SELECT`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `enrollment_id` | Mã ghi danh |
| 2 | `track` | Mảng |
| 3 | `paid_amount` | Số tiền đã trả |
| 4 | `track_total` | Tổng doanh thu đã trả của mảng |
| 5 | `pct_of_track` | Tỉ trọng của lượt ghi danh trong mảng, theo %, 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (18/18 dòng)

| enrollment_id | track | paid_amount | track_total | pct_of_track |
|---|---|---|---|---|
| 105 | Coding | 40 | 175 | 22.86 |
| 116 | Coding | 80 | 175 | 45.71 |
| 120 | Coding | 55 | 175 | 31.43 |
| 101 | Data | 150 | 660 | 22.73 |
| 107 | Data | 60 | 660 | 9.09 |
| 109 | Data | 120 | 660 | 18.18 |
| 114 | Data | 150 | 660 | 22.73 |
| 117 | Data | 60 | 660 | 9.09 |
| 119 | Data | 120 | 660 | 18.18 |
| 103 | Design | 90 | 315 | 28.57 |
| 106 | Design | 30 | 315 | 9.52 |
| 110 | Design | 90 | 315 | 28.57 |
| 113 | Design | 45 | 315 | 14.29 |
| 115 | Design | 60 | 315 | 19.05 |
| 102 | Marketing | 50 | 170 | 29.41 |
| 108 | Marketing | 50 | 170 | 29.41 |
| 112 | Marketing | 35 | 170 | 20.59 |
| 121 | Marketing | 35 | 170 | 20.59 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
