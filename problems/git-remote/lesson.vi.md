# Remote repository: push, pull & fetch

Cho tới giờ mọi thứ đều diễn ra trên máy bạn. Các team chia sẻ công việc thông qua một **remote repository**, thường được lưu trên GitHub, GitLab hoặc Bitbucket. Mỗi người có một bản sao đầy đủ của lịch sử; `push` gửi commit lên remote, `fetch` và `pull` lấy commit của người khác về.

## 1. Thuật ngữ

| Thuật ngữ | Ý nghĩa |
|---|---|
| **Remote** | Một bản sao khác của repository, có tên và URL. |
| **origin** | Tên mặc định của remote mà bạn đã clone về. |
| **Remote-tracking branch** | Hình ảnh chỉ đọc, nằm trên máy bạn, của một nhánh trên remote: `origin/main`. Được cập nhật khi `fetch` / `pull`. |
| **Upstream (tracking branch)** | Nhánh remote mà một nhánh local được liên kết, ví dụ `main` → `origin/main`. Cho phép chạy `git push` / `git pull` không cần tham số và hiển thị *ahead / behind* trong `git status`. |
| **Clone** | Bản sao đầy đủ trên máy của một remote repository: `git clone <url>`. |

```bash
git remote -v                         # liệt kê remote và URL
git remote add origin <url>           # nối một repo local có sẵn với remote
git clone https://github.com/org/analytics.git
```

## 2. push

`git push` đẩy các commit trên một nhánh lên nhánh tương ứng ở remote.

```bash
git push -u origin feature/retention   # lần push đầu của nhánh mới: tạo nhánh và đặt upstream
git push                               # các lần push sau (upstream đã được đặt)
```

Lần push sẽ bị **từ chối** khi nhánh trên remote có commit mà bạn chưa có:

```text
! [rejected]        main -> main (fetch first)
```

Đừng bao giờ "sửa" lỗi này bằng `git push --force` trên nhánh dùng chung: lệnh đó sẽ xóa commit của đồng đội khỏi remote. Hãy tích hợp công việc của họ trước (pull), rồi mới push.

## 3. fetch và pull

| Lệnh | Tác dụng | Có thay đổi working tree? |
|---|---|---|
| `git fetch` | Tải commit mới về và cập nhật `origin/*` | Không: chạy lúc nào cũng an toàn |
| `git pull` | `fetch` + tích hợp `origin/<nhánh>` vào nhánh hiện tại | Có |
| `git pull --rebase` | `fetch` + **rebase** các commit local lên trên `origin/<nhánh>` | Có |

![fetch và pull](/lessons/git-remote/fetch-vs-pull.svg)

`git fetch` rồi `git log --oneline main..origin/main` cho thấy đồng đội đã push những gì, trước khi bạn quyết định cách tích hợp.

### Pull làm gì trong từng tình huống

- Bạn không có commit local mới → pull là **fast-forward**: nhánh của bạn chỉ việc tiến lên.
- Cả bạn và remote đều có commit mới → `git pull` thông thường tạo một **merge commit** kiểu `Merge branch 'main' of github.com:org/analytics`; `git pull --rebase` thì đặt lại các commit của bạn lên trên, giữ lịch sử tuyến tính.

Nhiều team cấu hình `git config pull.rebase true` để việc pull không bao giờ tạo ra những merge commit gây nhiễu đó trên nhánh dùng chung.

## 4. Quy trình hằng ngày an toàn

```bash
git switch main
git pull                      # bắt đầu từ main mới nhất
git switch -c feature/funnel  # làm việc trên nhánh riêng
# ... sửa file, add, commit ...
git fetch
git rebase origin/main        # hoặc: git merge origin/main, nếu nhánh có người khác cùng dùng
git push -u origin feature/funnel
# mở pull request trên GitHub / GitLab
```

## 5. Pull request và code review

Trên GitHub / GitLab, bạn không merge thẳng vào `main`: bạn mở một **pull request** (GitLab gọi là merge request) từ nhánh của mình. Đồng đội review câu SQL, logic metric và phần kiểm thử, CI chạy các kiểm tra tự động, sau đó nhánh mới được merge (merge commit, squash hoặc rebase, tùy thiết lập của team). Với data team, review giúp bắt các lỗi JOIN sai, đếm trùng và định nghĩa metric bị lệch trước khi chúng lên dashboard.

![Từ nhánh đến pull request được merge](/lessons/git-remote/pull-request-flow.svg)

Pull request tốt thì nhỏ, có mô tả rõ (thay đổi gì, vì sao, đã kiểm tra thế nào, ảnh chụp kết quả) và gắn với ticket.

## 6. Xác thực (sơ lược)

Push lên remote được host cần thông tin xác thực: **SSH key** (`git@github.com:org/repo.git`) hoặc **HTTPS kèm personal access token**. GitHub không còn chấp nhận mật khẩu cho các thao tác git. Không bao giờ commit token vào repository.

## 7. Sai lầm thường gặp

- Quên `-u` ở lần push đầu, rồi thắc mắc vì sao `git pull` đòi chỉ định nhánh.
- `git push --force` lên `main` sau khi bị từ chối push.
- Làm việc nhiều ngày không pull, rồi gặp một conflict lớn.
- Commit trực tiếp lên `main` và push mà không review, trong khi team dùng pull request.
- Nghĩ rằng `origin/main` tự cập nhật: nó chỉ thay đổi khi `fetch` / `pull`.

## Ghi nhớ

- `origin` là remote mặc định; `origin/main` là hình ảnh trên máy bạn của nhánh đó, được làm mới bằng `fetch`.
- `git push -u origin <nhánh>` đăng nhánh lên remote và đặt upstream.
- `fetch` chỉ tải về; `pull` = fetch + merge; `pull --rebase` giữ lịch sử tuyến tính.
- Push bị từ chối nghĩa là: tích hợp trước, không bao giờ force push lên nhánh dùng chung.
- Chia sẻ công việc qua pull request và review.
