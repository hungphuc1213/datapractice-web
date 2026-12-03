# Rebase, fast-forward và gắn tag phát hành

> Khóa: **Git cho Data Analyst** · Chủ đề: **Rebase, stash, cherry-pick & tag** · Độ khó: **khó** · Dạng bài: **Lệnh Git**

## Bối cảnh

Tính năng scoring của bạn đã xong. Team muốn `main` tuyến tính và gắn tag cho mỗi lần phát hành.

## Repository xuất phát

Bạn đang ở `feature/scoring` (hai commit). `main` có thêm một commit sau khi tạo nhánh; các commit sửa các file khác nhau.

## Yêu cầu

- Rebase `feature/scoring` lên `main`.
- Fast-forward `main` tới nhánh vừa rebase (không tạo merge commit).
- Gắn tag `v1.2` cho đỉnh mới của `main` và kết thúc ở `main`.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `parents_main` | số parent của commit mà `main` trỏ tới (2 = merge commit) |
| `tags` | các tag |
| `log_v1_2` | commit message trên `v1.2` (first parent, mới nhất trước) |
| `merged_main` | các nhánh đã nằm trong `main` |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
