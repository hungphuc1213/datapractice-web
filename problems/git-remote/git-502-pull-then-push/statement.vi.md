# Pull thay đổi của đồng đội rồi push

> Khóa: **Git cho Data Analyst** · Chủ đề: **Remote repository: push, pull & fetch** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

Sáng nay một đồng đội đã push lên `main`. Bạn phải lấy commit của họ trước khi thêm commit của mình, nếu không lần push sẽ bị từ chối.

## Repository xuất phát

`main` local của bạn theo dõi `origin/main` và đang chậm hơn một commit. Working tree sạch.

## Yêu cầu

- Cập nhật `main` của bạn theo `origin/main`.
- Tạo `notes.md` với nội dung `Reviewed sales query` và commit với message `Add review notes`.
- Push `main` lên `origin`.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `remote_main` | commit message của `main` trên origin |
| `parents_main` | số parent của commit mà `main` trỏ tới (2 = merge commit) |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
