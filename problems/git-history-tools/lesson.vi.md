# Rebase, stash, cherry-pick & tag

Bốn công cụ này xử lý những tình huống mà analyst nào cũng gặp: một yêu cầu gấp đúng lúc đang làm dở việc khác, một bản sửa duy nhất cần lên production mà không kéo theo phần còn lại của nhánh, một nhánh feature cần vào `main` thành một đường thẳng gọn gàng, và đánh dấu phiên bản code nào đã tạo ra một báo cáo đã công bố.

## 1. stash: cất tạm công việc đang làm dở

Bạn đang làm dở một thay đổi thì có lỗi khẩn cấp. Bạn không thể commit công việc mới làm một nửa, và việc chuyển nhánh có thể bị từ chối hoặc kéo theo thay đổi đó. `git stash` lưu các thay đổi chưa commit và trả lại cho bạn một working tree sạch.

![Cất tạm công việc đang làm](/lessons/git-history-tools/stash.svg)

| Lệnh | Tác dụng |
|---|---|
| `git stash` (= `git stash push`) | Lưu thay đổi của file đã theo dõi (staged và unstaged) và làm sạch working tree |
| `git stash push -u -m "wip funnel"` | Stash cả file untracked (`-u`), kèm mô tả |
| `git stash list` | Xem các mục đã lưu: `stash@{0}` là mục mới nhất |
| `git stash pop` | Áp dụng lại mục mới nhất **và xóa nó** khỏi stash |
| `git stash apply` | Áp dụng lại nhưng **giữ** mục đó |
| `git stash drop` | Xóa một mục |

```bash
git stash
git switch -c hotfix/divide-by-zero
# sửa, add, commit
git switch main
git stash pop
```

Stash chỉ nằm trên máy bạn và rất dễ bị quên: chỉ nên stash trong thời gian ngắn, còn công việc dở dang kéo dài hơn vài giờ thì hãy commit trên một nhánh riêng.

## 2. cherry-pick: chép một commit

`git cherry-pick <commit>` áp dụng thay đổi của một commit lên nhánh hiện tại dưới dạng một commit **mới** (cùng thay đổi và message, hash mới).

```bash
git switch main
git cherry-pick develop        # commit mới nhất của develop
git cherry-pick a3f9c2e        # bất kỳ commit nào theo hash
```

Trường hợp dùng điển hình: một bản sửa được làm trên nhánh phát triển và production cần nó ngay, mà không kéo theo phần việc chưa xong bên cạnh. Hãy dùng có chừng mực: cùng một thay đổi giờ tồn tại hai lần trong lịch sử, và việc merge hai nhánh sau này có thể bị conflict.

## 3. rebase: đặt lại một nhánh lên nền mới

Nhánh của bạn bắt đầu từ một `main` cũ. `git rebase main` (khi đang đứng ở nhánh feature) lấy các commit của bạn và lần lượt áp dụng lại chúng lên trên `main` hiện tại:

![Rebase một nhánh tính năng](/lessons/git-history-tools/rebase.svg)

```
trước:                          sau git rebase main:
A --- B --- E   <- main          A --- B --- E   <- main
       \                                      \
        C --- D   <- feature                   C' --- D'   <- feature
```

`C'` và `D'` có cùng thay đổi với `C` và `D` nhưng hash mới: rebase **viết lại lịch sử**. Giờ `main` có thể fast-forward tới nhánh feature và lịch sử vẫn tuyến tính:

```bash
git switch feature/scoring
git rebase main
git switch main
git merge --ff-only feature/scoring
```

### Merge hay rebase?

| | Merge | Rebase |
|---|---|---|
| Lịch sử | Giữ đúng hình dạng thực tế, thêm merge commit | Tuyến tính, dễ đọc hơn |
| Viết lại commit | Không | Có (hash mới) |
| An toàn trên nhánh dùng chung | Có | Chỉ với commit chưa ai khác có |

Nguyên tắc vàng vẫn áp dụng: **chỉ rebase những commit chỉ có ở phía bạn** (nhánh feature local, hoặc trước khi push). Không bao giờ rebase một nhánh mà người khác đang làm việc dựa trên nó.

### Conflict khi rebase

Rebase áp dụng từng commit một; conflict sẽ dừng nó lại ở commit đó. Xử lý file, `git add <file>`, rồi `git rebase --continue`. `git rebase --abort` đưa về trạng thái trước khi rebase. Lưu ý khi rebase **"ours" là nhánh nền** và **"theirs" là commit của bạn đang được áp dụng lại**, ngược với khi merge.

`git rebase -i` (interactive) có thể sắp xếp lại, gộp (squash) và sửa các commit local trước khi chia sẻ; lệnh này mở editor nên được dùng trên máy của bạn, không dùng trong các bài tập ở đây.

## 4. Tag: đánh dấu một bản phát hành

**Tag** là một cái tên cố định gắn với một commit cụ thể, thường là một bản phát hành: `v1.2`, `report-2026-Q3`.

```bash
git tag v1.2                          # lightweight tag trên HEAD
git tag -a v1.2 -m "Churn model v1.2" # annotated tag (tác giả, thời gian, message): nên dùng cho bản phát hành
git tag                               # liệt kê tag
git push origin v1.2                  # tag không tự được push
```

Khác với nhánh, tag không bao giờ di chuyển. Với analytics, gắn tag cho commit đã tạo ra một dashboard đã công bố hay một phiên bản model giúp bạn tái tạo lại đúng các con số nhiều tháng sau.

Gắn tag **sau khi** commit phát hành đã ở đúng vị trí: tag tạo trước khi rebase sẽ vẫn trỏ tới commit cũ.

## 5. Sai lầm thường gặp

- Dùng `git stash apply` rồi quên drop: stash đầy dần những mục cũ.
- File untracked không được stash nếu thiếu `-u`.
- Cherry-pick hàng loạt commit thay vì merge cả nhánh.
- Rebase một nhánh mà đồng đội đã pull về, rồi force push.
- Gắn tag nhầm commit (trước khi rebase hoặc ở sai nhánh).

## Ghi nhớ

- `stash` cất tạm công việc chưa commit; `pop` lấy lại và xóa mục đó.
- `cherry-pick` chép một commit sang nhánh hiện tại.
- `rebase` đặt lại các commit của bạn lên nền mới để lịch sử tuyến tính; chỉ dùng với commit chưa chia sẻ.
- Khi conflict lúc rebase: xử lý, `add`, `rebase --continue` (hoặc `--abort`).
- Tag đánh dấu bản phát hành; ưu tiên annotated tag; nhớ push tag một cách tường minh.
