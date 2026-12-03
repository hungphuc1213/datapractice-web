# Cập nhật nhánh feature từ main

> Khóa: **Git cho Data Analyst** · Chủ đề: **Merge & xử lý conflict** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

Nhánh `feature/new-metrics` của bạn đang chậm hơn `main`. Trước khi mở pull request, bạn đưa `main` vào nhánh của mình; khi conflict, định nghĩa mới của bạn phải được giữ.

## Repository xuất phát

Bạn đang ở `feature/new-metrics`. `main` có hai commit mới hơn; một trong số đó sửa cùng dòng `metrics.yml` với nhánh của bạn.

## Yêu cầu

- Merge `main` vào `feature/new-metrics` (vẫn đứng ở nhánh feature).
- Xử lý conflict trong `metrics.yml` bằng cách giữ phiên bản của nhánh bạn.
- Hoàn tất với commit message `Merge main into feature/new-metrics`; working tree phải sạch.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `log_feature_new_metrics` | commit message trên `feature/new-metrics` (first parent, mới nhất trước) |
| `parents_feature_new_metrics` | số parent của commit mà `feature/new-metrics` trỏ tới (2 = merge commit) |
| `file_metrics_yml` | nội dung của `metrics.yml` trong thư mục làm việc |
| `files_feature_new_metrics` | các file đã commit trong `feature/new-metrics` kèm nội dung |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
