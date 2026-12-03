# Không đưa dữ liệu và secret vào Git

> Khóa: **Git cho Data Analyst** · Chủ đề: **Git cơ bản: repository, commit & lịch sử** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

File dữ liệu xuất ra và mật khẩu database không bao giờ được commit. Bạn thêm `.gitignore` để git không hiển thị chúng nữa.

## Repository xuất phát

`main` có một commit (`query.sql`). Untracked: `data/raw_sales.csv`, một file CSV khác ở thư mục gốc (`export.csv` ở Test case 1) và `.env`.

## Yêu cầu

- Tạo `.gitignore` gồm đúng hai dòng: `*.csv` rồi `.env`.
- Chỉ commit `.gitignore`, với message `Ignore data files and secrets`.
- Sau đó `git status` phải sạch: không file CSV và `.env` nào bị commit hay hiển thị.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `files_main` | các file đã commit trong `main` kèm nội dung |
| `status` | các dòng `git status --porcelain` (`clean` khi không còn gì) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
