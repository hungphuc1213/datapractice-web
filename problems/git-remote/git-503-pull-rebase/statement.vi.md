# Giữ main tuyến tính với pull --rebase

> Khóa: **Git cho Data Analyst** · Chủ đề: **Remote repository: push, pull & fetch** · Độ khó: **khó** · Dạng bài: **Lệnh Git**

## Bối cảnh

Bạn đã commit trên máy trong khi một đồng đội push lên `main`. Team không muốn có các merge commit kiểu `Merge branch 'main' of ...` trên `main`.

## Repository xuất phát

`main` local có một commit mà origin chưa có; `origin/main` có một commit mà bạn chưa có (sửa file khác nhau).

## Yêu cầu

- Lấy commit của đồng đội và đặt lại commit local của bạn lên trên nó (không tạo merge commit).
- Push `main` lên `origin`.
- Cả `main` và `origin/main` kết thúc với commit của bạn nằm trên commit của đồng đội.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `parents_main` | số parent của commit mà `main` trỏ tới (2 = merge commit) |
| `remote_main` | commit message của `main` trên origin |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
