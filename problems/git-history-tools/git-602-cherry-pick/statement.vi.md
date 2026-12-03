# Chép một bản sửa bằng cherry-pick

> Khóa: **Git cho Data Analyst** · Chủ đề: **Rebase, stash, cherry-pick & tag** · Độ khó: **trung bình** · Dạng bài: **Lệnh Git**

## Bối cảnh

Commit mới nhất trên `develop` sửa múi giờ của báo cáo. Production (`main`) cần bản sửa này ngay, nhưng không được lấy phần việc chưa xong cũng đang nằm trên `develop`.

## Repository xuất phát

Bạn đang ở `main`. `develop` có hai commit mà `main` chưa có: một phần việc chưa xong, rồi bản sửa (commit mới nhất).

## Yêu cầu

- Chỉ chép commit mới nhất của `develop` sang `main`, giữ nguyên message.
- Không lấy commit còn lại của `develop`.
- Giữ nguyên `develop`.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `head` | nhánh hiện tại |
| `log_main` | commit message trên `main` (first parent, mới nhất trước) |
| `files_main` | các file đã commit trong `main` kèm nội dung |
| `log_develop` | commit message trên `develop` (first parent, mới nhất trước) |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
