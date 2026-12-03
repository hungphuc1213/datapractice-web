# Cất tạm công việc để làm hotfix

> Khóa: **Git cho Data Analyst** · Chủ đề: **Rebase, stash, cherry-pick & tag** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Bạn đang sửa dở `report.sql` thì có lỗi khẩn cấp. Bạn cất tạm thay đổi chưa xong, sửa lỗi trên một nhánh riêng, rồi quay lại làm tiếp.

## Repository xuất phát

Bạn đang ở `main` với một thay đổi chưa commit trong `report.sql`.

## Yêu cầu

- Stash thay đổi đang làm dở.
- Tạo `hotfix/divide-by-zero` từ `main`, thay nội dung `report.sql` bằng `SELECT * FROM orders WHERE amount > 0;` và commit với message `Fix divide by zero`.
- Quay về `main` và lấy lại thay đổi đang làm dở; stash phải trống.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `branches` | các nhánh local |
| `log_hotfix_divide_by_zero` | commit message trên `hotfix/divide-by-zero` (first parent, mới nhất trước) |
| `files_hotfix_divide_by_zero` | các file đã commit trong `hotfix/divide-by-zero` kèm nội dung |
| `stash` | số mục trong stash |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |
| `file_report_sql` | nội dung của `report.sql` trong thư mục làm việc |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
