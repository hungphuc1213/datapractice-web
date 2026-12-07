# Merge & xử lý conflict

Nhánh chỉ có ích khi công việc trên đó được gộp lại. Merge kết hợp lịch sử của hai nhánh; phần lớn thời gian git tự làm được. Khi hai người cùng sửa **những dòng giống nhau**, git không thể đoán phiên bản nào đúng và yêu cầu bạn xử lý **conflict**. Xử lý conflict bình tĩnh và chính xác là kỹ năng hằng ngày trong mọi repository dùng chung.

## 1. Fast-forward và merge commit

| Tình huống | `git merge feature` làm gì | Lịch sử |
|---|---|---|
| `main` chưa thay đổi kể từ khi tạo nhánh | **Fast-forward**: dời `main` tới đỉnh của `feature` | Tuyến tính, không có commit mới |
| Cả hai nhánh đều có commit mới | **Three-way merge**: tạo một **merge commit** có hai parent | Cho thấy một nhánh đã được merge |

```
A --- B --- E ------- M   <- main   (M = merge commit, parent là E và D)
       \             /
        C --- D -----     <- feature
```

Các tùy chọn:

- `git merge --no-ff feature`: luôn tạo merge commit, kể cả khi có thể fast-forward (giữ feature như một khối rõ ràng trong lịch sử).
- `git merge --ff-only feature`: chỉ fast-forward, nếu không được thì từ chối.
- `git merge feature -m "Merge KPI cards"`: đặt message cho merge commit.

Luôn merge **vào** nhánh bạn đang đứng: để đưa `feature` vào `main`, trước hết `git switch main`.

## 2. Git merge như thế nào: three-way merge

Git so sánh ba phiên bản của mỗi file: **merge base** (commit chung gần nhất), nhánh hiện tại (**ours**) và nhánh đang được merge vào (**theirs**).

![Một three-way merge](/lessons/git-merging-conflicts/three-way-merge.svg)

- Chỉ một phía sửa → thay đổi đó được lấy tự động.
- Cả hai phía cùng sửa nhưng ở **những chỗ khác nhau** → hai thay đổi được gộp tự động.
- Cả hai phía cùng sửa **cùng những dòng** → **conflict**.

## 3. Cấu tạo của một conflict

`git merge` dừng lại và báo:

![Các dấu conflict trong file](/lessons/git-merging-conflicts/conflict-markers.svg)

```text
CONFLICT (content): Merge conflict in config.yml
Automatic merge failed; fix conflicts and then commit the result.
```

`git status` liệt kê file trong mục *Unmerged paths* (`UU config.yml`). Bên trong file:

```text
<<<<<<< HEAD
threshold: 0.15
=======
threshold: 0.12
>>>>>>> feature/alert-threshold
```

- Giữa `<<<<<<< HEAD` và `=======`: **ours** (nhánh hiện tại).
- Giữa `=======` và `>>>>>>>`: **theirs** (nhánh đang được merge vào).

## 4. Xử lý conflict

1. Quyết định nội dung cuối cùng đúng: của ours, của theirs, hay kết hợp do bạn tự viết.
2. Sửa file để nó chứa đúng nội dung đó, **không còn conflict marker nào**. Lối tắt cho cả file:
   - `git checkout --ours <file>` (hoặc `git restore --ours <file>`): giữ phiên bản của nhánh hiện tại.
   - `git checkout --theirs <file>` (hoặc `git restore --theirs <file>`): giữ phiên bản của nhánh được merge vào.
3. Đánh dấu đã xử lý: `git add <file>`.
4. Hoàn tất merge: `git commit` (git đề xuất sẵn message; `-m` để tự đặt).

Đổi ý? `git merge --abort` đưa repository về trạng thái trước khi merge.

### "Ours" là ai?

Phụ thuộc vào nơi bạn đang đứng:

| Bạn đang ở | Bạn chạy | `--ours` | `--theirs` |
|---|---|---|---|
| `main` | `git merge feature` | `main` | `feature` |
| `feature` | `git merge main` | `feature` | `main` |

(Khi **rebase** thì vai trò đảo ngược: "ours" là nhánh bạn đang rebase lên. Xem chủ đề 6.)

## 5. Conflict trong dự án dữ liệu

- **SQL và YAML**: thường là conflict văn bản nhỏ; đọc cả hai phiên bản và quy tắc nghiệp vụ trước khi chọn.
- **Notebook (`.ipynb`)**: là JSON chứa output và số thứ tự chạy, nên conflict liên tục. Xóa output trước khi commit, hoặc dùng công cụ như `nbdime` / `jupytext` để diff và merge notebook như văn bản.
- **File sinh tự động / file dữ liệu**: lẽ ra không nên nằm trong git (`.gitignore`).
- **Định nghĩa metric**: conflict thường là một bất đồng thật sự. Hãy trao đổi với người viết kia thay vì âm thầm chọn một bên.

## 6. Giảm conflict

- Giữ nhánh ngắn hạn và thường xuyên merge `main` vào (hoặc rebase).
- Commit nhỏ, tập trung.
- Thống nhất định dạng (SQL style, ký tự xuống dòng) để việc format lại không đụng tới mọi dòng.
- Tách file lớn (mỗi query một file, mỗi model một file).

## 7. Sai lầm thường gặp

- Merge sai chiều (đang đứng ở `feature` trong khi định cập nhật `main`).
- Commit file vẫn còn marker `<<<<<<<` / `>>>>>>>`.
- Nhầm `--ours` và `--theirs` khi cập nhật nhánh feature từ `main`.
- Luôn chọn phiên bản của mình mà không hiểu thay đổi bên kia.
- Hoảng khi đang merge dở: `git merge --abort` luôn dùng được cho tới khi bạn commit.

## Ghi nhớ

- Fast-forward khi `main` chưa thay đổi; nếu không thì tạo merge commit có hai parent (`--no-ff` để bắt buộc tạo).
- Conflict xảy ra khi cả hai phía sửa cùng dòng; marker cho thấy ours và theirs.
- Xử lý: sửa file (hoặc `checkout --ours/--theirs`), `git add`, `git commit`; hoặc `git merge --abort`.
- "Ours" là nhánh bạn đang đứng; "theirs" là nhánh bạn merge vào.
- Nhánh ngắn hạn và commit nhỏ giúp conflict luôn nhỏ.
