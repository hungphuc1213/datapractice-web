# Đổi tên và dọn dẹp nhánh

> Khóa: **Git cho Data Analyst** · Chủ đề: **Làm việc với nhánh (branch)** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

Team vừa áp dụng quy ước đặt tên nhánh (`fix/...`, `feature/...`). Repository của bạn vẫn còn một nhánh tên cũ và một nhánh đã được merge.

## Repository xuất phát

Các nhánh: `main` (đang đứng), `fix-typo` (một commit chưa merge) và `old-experiment` (đã merge vào `main`).

## Yêu cầu

- Đổi tên `fix-typo` thành `fix/dashboard-typo` (giữ nguyên commit của nó).
- Xóa `old-experiment` bằng tùy chọn xóa an toàn.
- Vẫn đứng ở `main`.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `branches` | các nhánh local |
| `log_fix_dashboard_typo` | commit message trên `fix/dashboard-typo` (first parent, mới nhất trước) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
