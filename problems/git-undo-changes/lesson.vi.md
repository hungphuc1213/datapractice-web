# Hoàn tác thay đổi: restore, reset, revert & amend

Ai cũng từng stage nhầm file, commit quá sớm hay làm hỏng một câu query. Git có thể hoàn tác gần như mọi thứ, nhưng lệnh đúng phụ thuộc vào **vị trí** của thay đổi (working tree, staging area, commit local, commit đã push) và việc người khác đã có thay đổi đó chưa. Chọn sai lệnh có thể làm mất công sức hoặc làm hỏng lịch sử của đồng đội.

## 1. Bản đồ hoàn tác

| Tình huống | Lệnh | Tác dụng |
|---|---|---|
| Hủy chỉnh sửa trong một file (chưa stage) | `git restore <file>` | File trở về phiên bản commit (hoặc stage) gần nhất. **Chỉnh sửa bị mất.** |
| Bỏ stage một file, giữ chỉnh sửa | `git restore --staged <file>` | File rời staging area; working tree không đổi. |
| Ngừng theo dõi file đã commit, giữ file trên ổ đĩa | `git rm --cached <file>` | Bị loại khỏi commit tiếp theo, file vẫn còn (nhớ thêm vào `.gitignore`). |
| Sửa commit gần nhất (message hoặc quên file), **chưa push** | `git commit --amend` | Thay commit gần nhất bằng một commit mới. |
| Bỏ các commit local, **chưa push** | `git reset` (xem bên dưới) | Dời con trỏ nhánh về phía sau. |
| Hoàn tác commit **đã chia sẻ** | `git revert <commit>` | Thêm một commit mới áp dụng thay đổi ngược lại. Lịch sử được giữ nguyên. |

![Chọn lệnh hoàn tác nào](/lessons/git-undo-changes/undo-map.svg)

Tài liệu cũ dùng `git checkout -- <file>` thay cho `git restore <file>`, và `git reset HEAD <file>` thay cho `git restore --staged <file>`. Các lệnh này vẫn chạy được.

## 2. Amend commit gần nhất

Bạn đã commit nhưng quên một file, hoặc gõ sai message:

```bash
git add chart.sql
git commit --amend -m "Add monthly report"
```

`--amend` không sửa commit cũ: nó tạo một commit **mới** (hash mới) thay thế commit đó. `git commit --amend --no-edit` giữ nguyên message và chỉ thêm các thay đổi đã stage.

## 3. reset: dời con trỏ nhánh

`git reset <commit>` dời nhánh hiện tại về `<commit>`. Ba chế độ khác nhau ở chỗ thay đổi của các commit bị "gỡ" sẽ đi đâu:

| Chế độ | Nhánh dời về | Staging area | Working tree | Dùng để |
|---|---|---|---|---|
| `--soft` | có | giữ thay đổi ở trạng thái staged | không đổi | Gộp nhiều commit local thành một |
| `--mixed` (mặc định) | có | thay đổi chuyển về unstaged | không đổi | Làm lại các commit với cách nhóm khác |
| `--hard` | có | đặt lại | **đặt lại: thay đổi bị xóa** | Bỏ hoàn toàn công việc local |

Tham chiếu tương đối rất tiện: `HEAD~1` là commit cha của HEAD, `HEAD~2` là commit "ông".

```bash
git reset --soft HEAD~2     # gỡ 2 commit cuối, giữ thay đổi ở trạng thái staged
git commit -m "Add churn dashboard"
```

`--hard` là lệnh nguy hiểm nhất trong công việc hằng ngày: thay đổi chưa commit mất luôn. (Commit thường vẫn khôi phục được trong một thời gian bằng `git reflog`, nhưng đừng trông cậy vào điều đó.)

## 4. revert: hoàn tác lịch sử dùng chung một cách an toàn

Khi một commit đã nằm trên nhánh dùng chung (`main`, đã push), **đừng** reset: đồng đội đã có commit đó, và viết lại nó sẽ tạo ra các lịch sử rẽ nhánh và buộc phải force push. Hãy dùng revert:

![reset và revert](/lessons/git-undo-changes/reset-vs-revert.svg)

```bash
git revert HEAD~1             # hoàn tác commit ngay trước commit cuối
git revert --no-edit a3f9c2e  # giữ message mặc định "Revert \"...\""
```

Revert thêm một commit mới có thay đổi ngược hẳn với commit mục tiêu. Không có gì bị xóa; lịch sử kể đầy đủ câu chuyện ("đã đổi công thức, rồi revert lại").

Nếu các commit sau đó cũng sửa đúng những dòng đó, revert có thể dừng lại vì conflict; bạn xử lý giống như conflict khi merge (chủ đề 4).

## 5. Nguyên tắc vàng

> **Không bao giờ viết lại lịch sử mà người khác đã có.**

Các lệnh viết lại lịch sử: `commit --amend`, `reset`, `rebase`, `push --force`. Dùng thoải mái với commit chỉ tồn tại trên máy bạn. Trên nhánh dùng chung, dùng `revert`.

## 6. Hướng dẫn chọn lệnh

1. Thay đổi chỉ nằm trong working tree? → `git restore <file>` (hoặc giữ lại).
2. Đã stage nhưng không nên stage? → `git restore --staged <file>`.
3. Nằm trong commit local gần nhất? → `git commit --amend`.
4. Có nhiều commit local bị sai? → `git reset --soft/--mixed/--hard`.
5. Commit đã push / đã chia sẻ? → `git revert`.

## 7. Sai lầm thường gặp

- Chạy `git restore <file>` trong khi định dùng `--staged`: chỉnh sửa bị hủy.
- `git reset --hard` khi vẫn còn thay đổi chưa commit mà bạn cần.
- Amend hoặc reset commit đã push, rồi force push đè lên công việc của đồng đội.
- `git rm <file>` (xóa khỏi ổ đĩa) trong khi chỉ muốn ngừng theo dõi (`--cached`).
- Revert nhầm commit vì đếm sai `HEAD~1`: hãy kiểm tra bằng `git log --oneline` trước.

## Ghi nhớ

- Working tree: `restore`; staging area: `restore --staged`; commit local gần nhất: `commit --amend`.
- `reset` dời nhánh: `--soft` giữ thay đổi ở staged, `--mixed` về unstaged, `--hard` xóa chúng.
- `revert` thêm một commit ngược lại và giữ nguyên lịch sử: lựa chọn an toàn cho nhánh dùng chung.
- Không bao giờ viết lại lịch sử mà người khác đã có.
