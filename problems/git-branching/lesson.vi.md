# Làm việc với nhánh (branch)

Nhánh cho phép bạn làm một thay đổi mà không ảnh hưởng tới người khác: một dashboard mới, một thử nghiệm với định nghĩa metric, một bản sửa lỗi. Trong git, nhánh rất "rẻ", nên các team chuyên nghiệp tạo một nhánh cho mỗi đầu việc và merge lại khi đã được review.

## 1. Bản chất của nhánh

Nhánh chỉ là một **cái tên trỏ tới một commit**. Khi bạn commit trên một nhánh, con trỏ tiến lên commit mới. `HEAD` trỏ tới nhánh bạn đang đứng.

![Nhánh và HEAD là con trỏ](/lessons/git-branching/branch-pointer.svg)

```
A --- B --- C   <- main  <- HEAD
```

Sau `git switch -c feature/churn` và một commit:

```
A --- B --- C   <- main
             \
              D   <- feature/churn  <- HEAD
```

`main` không di chuyển: công việc mới được cô lập trên `feature/churn`. Tạo nhánh không sao chép gì cả; git chỉ ghi một file 41 byte.

## 2. Các lệnh

| Lệnh | Tác dụng |
|---|---|
| `git branch` | Liệt kê nhánh local (`*` đánh dấu nhánh hiện tại). `git branch -a` gồm cả nhánh remote. |
| `git branch <tên>` | Tạo nhánh tại commit hiện tại (không chuyển sang). |
| `git switch <tên>` | Chuyển sang một nhánh có sẵn (cập nhật working tree). |
| `git switch -c <tên>` | Tạo nhánh và chuyển sang nhánh đó. |
| `git branch -m <cũ> <mới>` | Đổi tên nhánh. |
| `git branch -d <tên>` | Xóa nhánh **chỉ khi đã merge** (an toàn). |
| `git branch -D <tên>` | Xóa cưỡng bức, kể cả khi chưa merge: các commit của nó sẽ không còn truy cập được. |
| `git log --oneline --graph --all` | Xem mọi nhánh dưới dạng đồ thị. |

Lệnh cũ: `git checkout <tên>` = `git switch <tên>`, `git checkout -b <tên>` = `git switch -c <tên>`.

Khi chuyển nhánh, git thay các file trong working tree bằng phiên bản của nhánh đích. Nếu bạn có thay đổi chưa commit sẽ bị ghi đè, git sẽ từ chối: hãy commit, stash (chủ đề 6) hoặc hủy chúng trước.

## 3. Detached HEAD

`git switch --detach <commit>` (hoặc `git checkout <hash>`) đặt HEAD trực tiếp lên một commit thay vì một nhánh. Hữu ích để xem lại phiên bản cũ; nhưng commit tạo ra ở trạng thái này không thuộc nhánh nào. Muốn giữ lại thì tạo nhánh: `git switch -c rescue-work`.

## 4. Fast-forward merge

Nếu `main` chưa thay đổi kể từ khi bạn tạo nhánh, merge rất đơn giản: git chỉ dời con trỏ `main` tới đỉnh nhánh của bạn. Không có commit mới nào được tạo.

![Một fast-forward merge](/lessons/git-branching/fast-forward.svg)

```
trước:  A --- B   <- main          sau git merge feature:
               \                     A --- B --- C --- D   <- main, feature
                C --- D <- feature
```

```bash
git switch main
git merge --ff-only feature/dedupe   # từ chối nếu không fast-forward được
git branch -d feature/dedupe
```

Khi cả hai nhánh đều có commit mới, git cần một merge commit (chủ đề 4).

## 5. Đặt tên nhánh trong data team

Tên rõ ràng giúp danh sách nhánh dễ đọc:

| Tiền tố | Dùng cho | Ví dụ |
|---|---|---|
| `feature/` | Báo cáo, model, metric mới | `feature/churn-dashboard` |
| `fix/` | Sửa lỗi | `fix/revenue-double-count` |
| `hotfix/` | Sửa gấp lỗi trên production | `hotfix/null-division` |
| `experiment/` | Khám phá, có thể bỏ | `experiment/new-attribution` |
| `docs/` | Chỉ sửa tài liệu | `docs/metric-dictionary` |

Dùng chữ thường, dấu gạch ngang, và thêm mã ticket nếu team có dùng (`feature/DA-142-churn-dashboard`).

## 6. Chiến lược phân nhánh (tổng quan)

- **Feature branch workflow / GitHub flow**: `main` luôn ở trạng thái triển khai được; mọi thay đổi làm trên nhánh ngắn hạn, được review qua pull request rồi merge. Đây là lựa chọn phổ biến nhất với data team.
- **Git flow**: có các nhánh dài hạn `develop` và `release/`; hợp với phần mềm phát hành theo phiên bản, khá nặng nề với analytics.
- **Trunk-based development**: nhánh cực ngắn (vài giờ), merge vào `main` nhiều lần mỗi ngày kết hợp feature flag.

Dù chọn chiến lược nào: giữ nhánh ngắn hạn và merge thường xuyên để conflict luôn nhỏ.

## 7. Sai lầm thường gặp

- Làm trực tiếp trên `main` thay vì trên nhánh.
- Quên mình đang đứng ở nhánh nào: luôn xem `git status` (dòng đầu) trước khi commit.
- Tạo nhánh **sau khi** đã commit trên `main`: commit đó vẫn nằm trên `main`.
- Dùng `-D` để xóa một nhánh có công việc chưa từng được merge.
- Nhánh sống quá lâu, lệch xa `main` và kết thúc bằng những conflict khổng lồ.

## Ghi nhớ

- Nhánh là con trỏ di chuyển được tới một commit; HEAD trỏ tới nhánh hiện tại.
- `git switch -c <tên>` trước khi bắt đầu; commit chỉ đi vào nhánh đó.
- Đổi tên bằng `branch -m`; xóa nhánh đã merge bằng `branch -d` (`-D` để xóa cưỡng bức).
- Nếu `main` chưa thay đổi, merge là fast-forward (`--ff-only` để bắt buộc).
- Dùng tiền tố rõ ràng (`feature/`, `fix/`, `hotfix/`) và giữ nhánh ngắn hạn.
