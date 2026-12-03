# Revert một commit đã chia sẻ

> Khóa: **Git cho Data Analyst** · Chủ đề: **Hoàn tác thay đổi: restore, reset, revert & amend** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

Commit thứ hai trên `main` đã đổi công thức doanh thu và làm hỏng dashboard. `main` đang được cả team dùng chung, nên không được viết lại lịch sử.

## Repository xuất phát

`main` có ba commit: `Add revenue query`, một commit sửa `revenue.sql`, rồi `Document the revenue query`.

## Yêu cầu

- Hoàn tác thay đổi của commit thứ hai (commit ngay trước commit cuối) bằng một commit mới, dùng message revert mặc định của git.
- Giữ commit cuối cùng (thay đổi README).
- Không xóa hay viết lại commit nào đã có.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `file_revenue_sql` | nội dung của `revenue.sql` trong thư mục làm việc |
| `file_readme_md` | nội dung của `README.md` trong thư mục làm việc |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
