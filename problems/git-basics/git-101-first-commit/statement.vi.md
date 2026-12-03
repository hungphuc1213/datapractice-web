# Commit đầu tiên

> Khóa: **Git cho Data Analyst** · Chủ đề: **Git cơ bản: repository, commit & lịch sử** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Bạn bắt đầu quản lý phiên bản cho các báo cáo SQL của team analytics. Thư mục đã có một file báo cáo và README, cùng một file nháp mà bạn không muốn đưa vào lịch sử.

## Repository xuất phát

Một repository đã `git init` trên nhánh `main`, chưa có commit nào, với ba file untracked: `report.sql`, `README.md` và một file nháp (`scratch.txt` ở Test case 1).

## Yêu cầu

- Chỉ stage `report.sql` và `README.md`.
- Commit với message `Add revenue report`.
- Để file nháp ở trạng thái untracked.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `files_main` | các file đã commit trong `main` kèm nội dung |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
