# Push một nhánh mới

> Khóa: **Git cho Data Analyst** · Chủ đề: **Remote repository: push, pull & fetch** · Độ khó: **dễ** · Dạng bài: **Lệnh Git**

## Bối cảnh

Query retention của bạn đã sẵn sàng để review. Nhánh mới chỉ có trên máy bạn; bạn đẩy nó lên `origin` và liên kết để các lần `git push` / `git pull` sau không cần tham số.

## Repository xuất phát

`origin` có `main`. Bạn đang ở nhánh local `feature/retention`, có hơn `main` một commit.

## Yêu cầu

- Push `feature/retention` lên `origin`.
- Đặt `origin/feature/retention` làm upstream ngay trong cùng lệnh.
- Không thay đổi `main` trên origin.

## Trạng thái repository được kiểm tra

| Cột | Kiểm tra gì |
|---|---|
| `remote_feature_retention` | commit message của `feature/retention` trên origin |
| `upstream_feature_retention` | upstream (nhánh theo dõi) của `feature/retention` |
| `remote_main` | commit message của `main` trên origin |

## Ghi chú

- Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.
- Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị.
