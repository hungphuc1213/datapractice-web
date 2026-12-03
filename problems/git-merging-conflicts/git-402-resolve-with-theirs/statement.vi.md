# Xử lý conflict: giữ phiên bản của nhánh kia

> Khóa: **Git cho Data Analyst** · Chủ đề: **Merge & xử lý conflict** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

Hai người cùng sửa ngưỡng cảnh báo trong `config.yml`. Team data-quality sở hữu thiết lập này, nên nhánh của họ được ưu tiên.

## Repository xuất phát

`main` và `feature/alert-threshold` cùng sửa một dòng của `config.yml`. Bạn đang ở `main`.

## Yêu cầu

- Merge `feature/alert-threshold` vào `main`.
- Xử lý conflict trong `config.yml` bằng cách giữ phiên bản của `feature/alert-threshold`.
- Hoàn tất merge với commit message `Merge alert threshold`; working tree phải sạch.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `parents_main` | số parent của commit mà `main` trỏ tới (2 = merge commit) |
| `file_config_yml` | nội dung của `config.yml` trong thư mục làm việc |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- `git restore --theirs config.yml` là cách viết mới của `git checkout --theirs config.yml`.
- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
