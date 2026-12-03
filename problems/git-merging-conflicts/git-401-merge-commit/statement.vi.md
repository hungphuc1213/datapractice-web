# Merge kèm merge commit

> Khóa: **Git cho Data Analyst** · Chủ đề: **Merge & xử lý conflict** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Cả `main` và `feature/kpi-cards` đều có commit mới kể từ khi tách nhánh. Team giữ dấu vết công việc feature trong lịch sử bằng merge commit.

## Repository xuất phát

`main` và `feature/kpi-cards` mỗi nhánh có một commit mà nhánh kia không có. Bạn đang ở `main`. Hai nhánh sửa các file khác nhau.

## Yêu cầu

- Merge `feature/kpi-cards` vào `main` với message của merge commit là `Merge KPI cards`.
- Giữ lại nhánh feature (không xóa).
- Vẫn đứng ở `main`.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `parents_main` | số parent của commit mà `main` trỏ tới (2 = merge commit) |
| `merged_main` | các nhánh đã nằm trong `main` |
| `files_main` | các file đã commit trong `main` kèm nội dung |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
