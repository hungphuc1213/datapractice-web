# Git cơ bản: repository, commit & lịch sử

Analyst viết SQL, notebook, model dbt và định nghĩa dashboard thay đổi hằng tuần. Không có version control, bạn sẽ gặp cảnh `report_final_v3_REAL.sql`, không biết ai đã sửa công thức metric, và không có đường quay lại khi một câu query bị hỏng. **Git** ghi lại mọi phiên bản của dự án, cho phép nhiều người làm song song, và là công cụ chuẩn đứng sau GitHub, GitLab và mọi data team hiện đại.

## 1. Khái niệm cốt lõi

| Thuật ngữ | Ý nghĩa |
|---|---|
| **Repository (repo)** | Một thư mục dự án mà git theo dõi lịch sử. Lịch sử nằm trong thư mục ẩn `.git`. |
| **Commit** | Một snapshot của các file được theo dõi tại một thời điểm, kèm tác giả, thời gian, message và con trỏ tới commit cha (parent). Được định danh bằng một mã hash như `a3f9c2e`. |
| **Working tree** | Các file bạn nhìn thấy và chỉnh sửa trên ổ đĩa. |
| **Staging area (index)** | Danh sách các thay đổi sẽ được đưa vào commit tiếp theo. |
| **HEAD** | Con trỏ tới commit (thường thông qua một nhánh) mà bạn đang đứng. |
| **Branch** | Một cái tên di chuyển được, trỏ tới một commit (mặc định là `main`). Học ở chủ đề 3. |

![Thư mục làm việc, vùng staging và repository](/lessons/git-basics/three-areas.svg)

### Ba khu vực

```
working tree  --git add-->  staging area  --git commit-->  repository (lịch sử)
     ^                                                          |
     +------------------- git restore / git checkout -----------+
```

Bạn sửa file trong working tree, chọn thay đổi nào sẽ được đưa vào bằng `git add`, rồi ghi lại bằng `git commit`. Staging area cho phép bạn commit **một phần** công việc: ví dụ câu query đã xong nhưng không kèm file nháp.

### Trạng thái của file

| Trạng thái | Ý nghĩa | `git status` hiển thị |
|---|---|---|
| Untracked | File mới, git chưa từng ghi nhận | `??` |
| Modified | File đã theo dõi bị sửa, chưa stage | ` M` (màu đỏ) |
| Staged | Thay đổi đã được đưa vào commit tiếp theo | `M ` / `A ` (màu xanh) |
| Committed / unmodified | Giống hệt commit gần nhất | không liệt kê |

## 2. Các lệnh dùng hằng ngày

| Lệnh | Tác dụng |
|---|---|
| `git init` | Biến thư mục hiện tại thành repository (tạo `.git`). |
| `git status` | Hiển thị nhánh hiện tại, file đã stage, đã sửa và untracked. Hãy chạy liên tục. |
| `git add <file>` | Stage một file (mới hoặc đã sửa). `git add <thư mục>` stage cả thư mục. |
| `git add .` | Stage **tất cả** trong thư mục hiện tại, kể cả những file bạn có thể không muốn. Dùng cẩn thận. |
| `git commit -m "message"` | Ghi lại snapshot đã stage. |
| `git log` | Liệt kê commit, mới nhất trước. `git log --oneline --graph --all` cho đồ thị gọn. |
| `git diff` | Các thay đổi trong working tree chưa stage. `git diff --staged` cho thấy những gì sắp được commit. |
| `git show <commit>` | Chi tiết và diff của một commit. |

![Vòng lặp git hằng ngày](/lessons/git-basics/daily-loop.svg)

Một vòng làm việc điển hình:

```bash
git status
git add revenue.sql README.md
git diff --staged
git commit -m "Add revenue report"
git log --oneline
```

## 3. Viết commit message tốt

Commit message là tài liệu về lịch sử dự án. Message tốt:

- Dùng **thể mệnh lệnh** (imperative), như một câu ra lệnh: `Add churn query`, `Fix revenue filter`, không phải `added stuff`.
- Dòng đầu ngắn (khoảng 50 ký tự) mô tả **cái gì** thay đổi; nếu cần, thêm chi tiết ở các dòng sau (vì sao, như thế nào).
- Mỗi commit một thay đổi logic: "Add churn query" và "Rename columns in dashboard" là hai commit.

Tệ: `update`, `fix`, `wip`, `final`. Tốt: `Exclude test accounts from conversion rate`.

Nhiều team Việt Nam vẫn viết commit message bằng tiếng Anh để thống nhất với code và công cụ; điều quan trọng là cả team theo cùng một quy ước.

## 4. .gitignore: những gì không bao giờ được commit

Một số file phải nằm ngoài lịch sử:

| Không bao giờ commit | Lý do |
|---|---|
| File dữ liệu xuất ra (`*.csv`, `*.parquet`, `data/`) | Dung lượng lớn, thay đổi liên tục, có thể chứa dữ liệu cá nhân |
| Secret (`.env`, API key, mật khẩu) | Ai có quyền vào repo cũng thấy, và tồn tại mãi trong lịch sử |
| File sinh tự động (`__pycache__/`, `.ipynb_checkpoints/`, output của build) | Có thể tạo lại |
| Thiết lập editor cá nhân (`.vscode/`, `.DS_Store`) | Gây nhiễu cho người khác |

File `.gitignore` liệt kê các pattern mà git phải bỏ qua:

```text
*.csv
data/
.env
__pycache__/
```

Quan trọng: `.gitignore` chỉ có tác dụng với file **untracked**. Nếu file đã được commit, thêm nó vào `.gitignore` không làm nó biến mất; bạn cần thêm `git rm --cached <file>`. Và một khi secret đã bị commit, hãy coi như nó đã lộ: đổi mật khẩu ngay.

## 5. Cấu hình git một lần

Trước commit đầu tiên trên một máy tính mới:

```bash
git config --global user.name "Ho Ten"
git config --global user.email "ban@congty.com"
git config --global init.defaultBranch main
```

Không có `--global` thì thiết lập chỉ áp dụng cho repository hiện tại.

## 6. Sai lầm thường gặp

- Dùng `git add .` theo thói quen và commit luôn file dữ liệu, secret hoặc file nháp.
- Commit mà không xem `git status` / `git diff --staged` trước.
- Dồn thành một commit khổng lồ cuối tuần thay vì nhiều commit nhỏ, mỗi commit một thay đổi logic.
- Message mơ hồ khiến lịch sử trở nên vô dụng.
- Thêm file vào `.gitignore` sau khi đã commit và nghĩ rằng nó sẽ tự biến mất.

## Ghi nhớ

- Working tree → `git add` → staging area → `git commit` → lịch sử.
- `git status` cho biết mỗi file đang ở đâu; `git diff --staged` cho thấy những gì sắp được commit.
- Stage theo tên file khi chỉ một số thay đổi thuộc về commit.
- Viết commit message ở thể mệnh lệnh, cụ thể, mỗi commit một thay đổi logic.
- Loại dữ liệu, secret và file sinh tự động bằng `.gitignore`, viết trước khi stage.
