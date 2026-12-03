# Sửa commit gần nhất

> Khóa: **Git cho Data Analyst** · Chủ đề: **Hoàn tác thay đổi: restore, reset, revert & amend** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Bạn vừa commit báo cáo tháng nhưng message bị sai chính tả và quên đưa file query biểu đồ vào. Chưa push lên đâu cả.

## Repository xuất phát

`main` có hai commit; commit cuối là `Add montly report`. `chart.sql` đang untracked.

## Yêu cầu

- Đưa `chart.sql` vào commit gần nhất thay vì tạo commit mới.
- Đổi message của commit đó thành `Add monthly report`.
- `main` vẫn có đúng hai commit.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `files_main` | các file đã commit trong `main` kèm nội dung |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Chỉ amend commit chưa push: lệnh này viết lại lịch sử.
- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
