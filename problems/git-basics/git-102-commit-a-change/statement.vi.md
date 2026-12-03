# Commit một thay đổi

> Khóa: **Git cho Data Analyst** · Chủ đề: **Git cơ bản: repository, commit & lịch sử** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Quản lý đã review `report.sql`. Bạn thêm một dòng ghi chú review vào cuối file và ghi lại thay đổi.

## Repository xuất phát

`main` có một commit gồm `report.sql` và `README.md`; working tree sạch.

## Yêu cầu

- Thêm dòng `-- reviewed by finance` vào cuối `report.sql` (giữ nguyên các dòng cũ).
- Commit đúng thay đổi đó với message `Mark report as reviewed`.
- Sau đó working tree phải sạch.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `file_report_sql` | nội dung của `report.sql` trong thư mục làm việc |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
