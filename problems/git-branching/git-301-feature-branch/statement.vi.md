# Làm việc trên nhánh feature

> Khóa: **Git cho Data Analyst** · Chủ đề: **Làm việc với nhánh (branch)** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Bạn bắt đầu làm báo cáo churn. Quy tắc của team: việc mới làm trên nhánh riêng, không bao giờ làm trực tiếp trên `main`.

## Repository xuất phát

`main` có một commit (`kpi.sql`).

## Yêu cầu

- Tạo nhánh `feature/churn-report` từ `main` và chuyển sang nhánh đó.
- Tạo `churn.sql` với nội dung `SELECT * FROM churned_users;` và commit với message `Add churn report`.
- Cuối cùng chuyển về `main`; `main` không được chứa commit mới.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `branches` | các nhánh local |
| `log_feature_churn_report` | commit message trên `feature/churn-report` (first parent, mới nhất trước) |
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |

## Ghi chú

- `git checkout -b <tên>` là cách viết cũ tương đương `git switch -c <tên>`.
- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
