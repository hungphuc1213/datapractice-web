# Fast-forward một nhánh đã hoàn thành

> Khóa: **Git cho Data Analyst** · Chủ đề: **Làm việc với nhánh (branch)** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

`feature/dedupe` đã xong và `main` chưa thay đổi kể từ lúc tạo nhánh. Team muốn lịch sử tuyến tính ở đây, rồi xóa nhánh đi.

## Repository xuất phát

`main` có một commit; `feature/dedupe` có thêm hai commit nối tiếp. Bạn đang đứng ở `main`.

## Yêu cầu

- Đưa hai commit của `feature/dedupe` vào `main` theo kiểu fast-forward (không tạo merge commit).
- Sau đó xóa `feature/dedupe`.
- Vẫn đứng ở `main`.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `branches` | các nhánh local |
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `parents_main` | số parent của commit mà `main` trỏ tới (2 = merge commit) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
