# Bỏ stage một file

> Khóa: **Git cho Data Analyst** · Chủ đề: **Hoàn tác thay đổi: restore, reset, revert & amend** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Bạn đã `git add` file cấu hình pipeline, nhưng `secrets.env` cũng lọt vào staging area. File này không được commit.

## Repository xuất phát

`main` có một commit. `pipeline.yml` và `secrets.env` đều đang được stage.

## Yêu cầu

- Đưa `secrets.env` ra khỏi staging area nhưng giữ file trên ổ đĩa.
- Commit `pipeline.yml` với message `Add pipeline config`.
- `secrets.env` vẫn ở trạng thái untracked.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `files_main` | các file đã commit trong `main` kèm nội dung |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |
| `file_secrets_env` | nội dung của `secrets.env` trong thư mục làm việc |

## Ghi chú

- `git reset HEAD <file>` làm việc giống `git restore --staged <file>` (cú pháp cũ).
- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
