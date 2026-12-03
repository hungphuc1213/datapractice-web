# scripts/authoring/gen_git_quizzes.py
"""Git for Data Analysts (git-*) quizzes: 2 per topic (concepts, applied cases), decision 2026-12-01.
Each question gives the full situation (current branch, what is staged / pushed) and has exactly one right answer.

Run: python scripts/authoring/gen_git_quizzes.py [problems_root]
"""

from __future__ import annotations

import sys
from pathlib import Path

import theory_quiz_lib
from theory_quiz_lib import order, write_quiz

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if ROOT is not None:
    theory_quiz_lib.ROOT = ROOT


def q(p: str, pv: str, opts: list, opts_vi: list | None, ans: int, ex: str, exv: str) -> tuple:
    return (p, pv, opts, opts_vi, ans, ex, exv)


# ================================================================ T1 basics
write_quiz("git-basics", 1, "Git basics: concepts", "Git cơ bản: khái niệm", [
    q("Where does a change go after `git add report.sql`?", "Sau `git add report.sql`, thay đổi nằm ở đâu?",
      ["In the staging area, ready for the next commit", "In the history, as a new commit", "On the remote repository", "Nowhere until you push"],
      ["Trong staging area, chờ commit tiếp theo", "Trong lịch sử, thành một commit mới", "Trên remote repository", "Không ở đâu cho tới khi push"], 0,
      "`git add` stages the change; only `git commit` records it in the history.", "`git add` chỉ stage thay đổi; phải `git commit` thì nó mới vào lịch sử."),
    q("`git status` shows `?? notes.txt`. What does it mean?", "`git status` hiển thị `?? notes.txt`. Điều đó có nghĩa là gì?",
      ["notes.txt is untracked: git has never recorded it", "notes.txt is staged", "notes.txt has a conflict", "notes.txt was deleted"],
      ["notes.txt là untracked: git chưa từng ghi nhận nó", "notes.txt đã được stage", "notes.txt đang bị conflict", "notes.txt đã bị xóa"], 0,
      "`??` marks untracked files.", "`??` đánh dấu file untracked."),
    q("Which command shows the changes that will go into the next commit?", "Lệnh nào cho thấy các thay đổi sẽ đi vào commit tiếp theo?",
      ["git diff --staged", "git diff", "git log", "git show HEAD"], None, 0,
      "`git diff` alone shows unstaged changes; `--staged` shows what is staged.", "`git diff` không kèm tùy chọn cho thấy thay đổi chưa stage; `--staged` cho thấy những gì đã stage."),
    q("Which commit message follows good practice?", "Commit message nào theo đúng thực hành tốt?",
      ["Exclude test accounts from conversion rate", "update", "fixed some stuff", "final version 2"], None, 0,
      "Imperative mood, specific about what changed.", "Viết ở thể mệnh lệnh, nêu cụ thể cái gì thay đổi."),
    q("`secrets.env` was committed last week. You now add `.env` patterns to `.gitignore`. What happens to the committed file?",
      "`secrets.env` đã bị commit từ tuần trước. Giờ bạn thêm pattern `.env` vào `.gitignore`. File đã commit sẽ ra sao?",
      ["It stays tracked and in the history; you also need `git rm --cached` and should rotate the secret", "It disappears from the history automatically",
       "It is deleted from disk", "Git refuses to commit the .gitignore"],
      ["Nó vẫn được theo dõi và nằm trong lịch sử; cần thêm `git rm --cached` và nên đổi secret", "Nó tự biến mất khỏi lịch sử",
       "Nó bị xóa khỏi ổ đĩa", "Git từ chối commit file .gitignore"], 0,
      ".gitignore only affects untracked files, and a committed secret must be considered leaked.",
      ".gitignore chỉ có tác dụng với file untracked, và secret đã commit phải coi như đã lộ."),
], ROOT)

write_quiz("git-basics", 2, "Git basics: applied cases", "Git cơ bản: tình huống", [
    q("Your folder has `report.sql`, `README.md` and `scratch.txt` (untracked). You want to commit only the first two. Which commands are right?",
      "Thư mục có `report.sql`, `README.md` và `scratch.txt` (untracked). Bạn chỉ muốn commit hai file đầu. Lệnh nào đúng?",
      ["git add report.sql README.md, then git commit -m \"Add revenue report\"", "git add ., then git commit -m \"Add revenue report\"",
       "git commit -m \"Add revenue report\" report.sql", "git push report.sql README.md"],
      ["git add report.sql README.md, rồi git commit -m \"Add revenue report\"", "git add ., rồi git commit -m \"Add revenue report\"",
       "git commit -m \"Add revenue report\" report.sql", "git push report.sql README.md"], 0,
      "Name the files you want to stage; `git add .` would include the scratch file.", "Liệt kê đúng file cần stage; `git add .` sẽ kéo theo cả file nháp."),
    q("You run `echo \"-- reviewed\" > report.sql` on a file that had 20 lines. What happens?",
      "Bạn chạy `echo \"-- reviewed\" > report.sql` trên một file đang có 20 dòng. Điều gì xảy ra?",
      ["The file is replaced by a single line", "The line is appended after line 20", "Git stages the change automatically", "Nothing, git blocks it"],
      ["File bị thay bằng đúng một dòng", "Dòng được thêm vào sau dòng 20", "Git tự động stage thay đổi", "Không có gì, git chặn lại"], 0,
      "`>` overwrites; `>>` appends.", "`>` ghi đè; `>>` thêm vào cuối."),
    order("Put a normal commit cycle in order.", "Sắp xếp một vòng commit thông thường.",
          ["Edit the files", "git status", "git add <files>", "git diff --staged", "git commit -m \"...\""],
          "Edit, check, stage, review what is staged, commit.", "Sửa, kiểm tra, stage, xem lại phần đã stage, commit.",
          items_vi=["Sửa file", "git status", "git add <file>", "git diff --staged", "git commit -m \"...\""]),
    q("Which line in `.gitignore` keeps every CSV file, in any folder, out of git?", "Dòng nào trong `.gitignore` giữ mọi file CSV, ở mọi thư mục, nằm ngoài git?",
      ["*.csv", "csv", "/csv/", ".csv/"], None, 0, "`*.csv` matches any file ending in .csv.", "`*.csv` khớp mọi file kết thúc bằng .csv."),
    q("You run `git commit -m \"Add churn query\"` but nothing is staged. What does git do?",
      "Bạn chạy `git commit -m \"Add churn query\"` nhưng chưa stage gì. Git làm gì?",
      ["Refuses: \"nothing added to commit\"", "Commits every modified file", "Creates an empty commit", "Pushes the last commit"],
      ["Từ chối: \"nothing added to commit\"", "Commit mọi file đã sửa", "Tạo một commit rỗng", "Push commit gần nhất"], 0,
      "Only staged changes are committed; stage first (or use `git commit -a` for tracked files).",
      "Chỉ thay đổi đã stage mới được commit; hãy stage trước (hoặc dùng `git commit -a` cho file đã theo dõi)."),
], ROOT)

# ================================================================ T2 undo
write_quiz("git-undo-changes", 1, "Undoing changes: concepts", "Hoàn tác thay đổi: khái niệm", [
    q("You staged `secrets.env` by mistake and want to keep the file on disk. Which command?", "Bạn lỡ stage `secrets.env` và muốn giữ file trên ổ đĩa. Dùng lệnh nào?",
      ["git restore --staged secrets.env", "git restore secrets.env", "git rm secrets.env", "git reset --hard"], None, 0,
      "`--staged` only removes the file from the staging area.", "`--staged` chỉ đưa file ra khỏi staging area."),
    q("What does `git restore report.sql` do to unstaged edits in report.sql?", "`git restore report.sql` làm gì với chỉnh sửa chưa stage trong report.sql?",
      ["Discards them: the file returns to the last committed (or staged) version", "Stages them", "Commits them", "Moves them to the stash"],
      ["Hủy chúng: file trở về phiên bản commit (hoặc stage) gần nhất", "Stage chúng", "Commit chúng", "Đưa chúng vào stash"], 0,
      "The edits are lost, so be sure before running it.", "Chỉnh sửa sẽ mất, nên hãy chắc chắn trước khi chạy."),
    q("After `git reset --soft HEAD~2`, where are the changes of the two removed commits?", "Sau `git reset --soft HEAD~2`, thay đổi của hai commit bị gỡ nằm ở đâu?",
      ["Staged, ready to be committed again", "Deleted", "Unstaged in the working tree", "On the remote"],
      ["Ở trạng thái staged, sẵn sàng commit lại", "Bị xóa", "Ở trạng thái unstaged trong working tree", "Trên remote"], 0,
      "--soft keeps them staged; --mixed (default) unstages them; --hard deletes them.", "--soft giữ chúng ở staged; --mixed (mặc định) đưa về unstaged; --hard xóa chúng."),
    q("A bad commit is already on the shared `main` branch. What is the safe way to undo it?", "Một commit lỗi đã nằm trên nhánh dùng chung `main`. Cách hoàn tác an toàn là gì?",
      ["git revert <commit>", "git reset --hard <commit>~1 then git push --force", "git commit --amend", "Delete the branch"],
      ["git revert <commit>", "git reset --hard <commit>~1 rồi git push --force", "git commit --amend", "Xóa nhánh"], 0,
      "Revert adds an opposite commit without rewriting the history teammates have.", "Revert thêm một commit ngược lại mà không viết lại lịch sử đồng đội đang có."),
    q("What does `git commit --amend` actually do?", "`git commit --amend` thực chất làm gì?",
      ["Replaces the last commit with a new commit (new hash)", "Edits the last commit in place, same hash", "Adds a commit on top", "Pushes the last commit again"],
      ["Thay commit gần nhất bằng một commit mới (hash mới)", "Sửa trực tiếp commit gần nhất, giữ nguyên hash", "Thêm một commit lên trên", "Push lại commit gần nhất"], 0,
      "It rewrites history, so amend only commits you have not pushed.", "Lệnh này viết lại lịch sử, nên chỉ amend commit chưa push."),
], ROOT)

write_quiz("git-undo-changes", 2, "Undoing changes: applied cases", "Hoàn tác thay đổi: tình huống", [
    q("You just committed `Add montly report` (not pushed) and forgot `chart.sql`. What is the cleanest fix?",
      "Bạn vừa commit `Add montly report` (chưa push) và quên `chart.sql`. Cách sửa gọn nhất là gì?",
      ["git add chart.sql, then git commit --amend -m \"Add monthly report\"", "git add chart.sql, then git commit -m \"Add monthly report\"",
       "git revert HEAD", "git reset --hard HEAD~1"],
      ["git add chart.sql, rồi git commit --amend -m \"Add monthly report\"", "git add chart.sql, rồi git commit -m \"Add monthly report\"",
       "git revert HEAD", "git reset --hard HEAD~1"], 0,
      "Amend replaces the unpushed commit with the corrected one; a new commit would keep the typo.", "Amend thay commit chưa push bằng bản đã sửa; commit mới thì vẫn giữ commit có lỗi chính tả."),
    q("`main` (shared) has commits A ← B ← C (C is the latest). B broke the dashboard. Which command undoes B and keeps C?",
      "`main` (dùng chung) có các commit A ← B ← C (C mới nhất). B làm hỏng dashboard. Lệnh nào hoàn tác B mà vẫn giữ C?",
      ["git revert HEAD~1", "git revert HEAD", "git reset --hard HEAD~2", "git reset --soft HEAD~1"], None, 0,
      "HEAD is C, HEAD~1 is B; revert adds an opposite commit and keeps C.", "HEAD là C, HEAD~1 là B; revert thêm commit ngược lại và vẫn giữ C."),
    q("You want to stop tracking `config.local.yml` but keep it on your disk. Which command?", "Bạn muốn ngừng theo dõi `config.local.yml` nhưng vẫn giữ file trên ổ đĩa. Dùng lệnh nào?",
      ["git rm --cached config.local.yml", "git rm config.local.yml", "git restore config.local.yml", "git reset --hard"], None, 0,
      "`--cached` removes it from the index only; then add it to .gitignore and commit.", "`--cached` chỉ gỡ khỏi index; sau đó thêm vào .gitignore và commit."),
    q("You made 3 small local commits (not pushed) and want them as one commit. Which approach works?",
      "Bạn có 3 commit local nhỏ (chưa push) và muốn gộp thành một commit. Cách nào làm được?",
      ["git reset --soft HEAD~3, then git commit -m \"Add churn dashboard\"", "git revert HEAD~3", "git reset --hard HEAD~3, then git commit", "git push --force"],
      ["git reset --soft HEAD~3, rồi git commit -m \"Add churn dashboard\"", "git revert HEAD~3", "git reset --hard HEAD~3, rồi git commit", "git push --force"], 0,
      "--soft keeps all changes staged so one commit can record them; --hard would delete them.", "--soft giữ toàn bộ thay đổi ở staged để ghi lại bằng một commit; --hard sẽ xóa chúng."),
    q("Which command is the most dangerous for uncommitted work?", "Lệnh nào nguy hiểm nhất với công việc chưa commit?",
      ["git reset --hard", "git status", "git restore --staged <file>", "git log"], None, 0,
      "It resets the working tree; uncommitted changes are lost.", "Lệnh này đặt lại working tree; thay đổi chưa commit sẽ mất."),
], ROOT)

# ================================================================ T3 branches
write_quiz("git-branching", 1, "Branches: concepts", "Làm việc với nhánh: khái niệm", [
    q("What is a git branch?", "Nhánh (branch) trong git là gì?",
      ["A movable name that points to a commit", "A full copy of the project folder", "A separate repository", "A backup on the server"],
      ["Một cái tên di chuyển được, trỏ tới một commit", "Một bản sao đầy đủ của thư mục dự án", "Một repository riêng", "Một bản sao lưu trên server"], 0,
      "Creating a branch copies nothing; it only writes a pointer.", "Tạo nhánh không sao chép gì; git chỉ ghi một con trỏ."),
    q("Which command creates the branch `feature/churn` and switches to it?", "Lệnh nào tạo nhánh `feature/churn` và chuyển sang nhánh đó?",
      ["git switch -c feature/churn", "git branch feature/churn", "git switch feature/churn (when it does not exist)", "git merge feature/churn"],
      ["git switch -c feature/churn", "git branch feature/churn", "git switch feature/churn (khi nhánh chưa tồn tại)", "git merge feature/churn"], 0,
      "`git branch <name>` creates without switching; `switch -c` does both.", "`git branch <tên>` tạo mà không chuyển; `switch -c` làm cả hai."),
    q("What does `git branch -d old-experiment` do if the branch was never merged?", "`git branch -d old-experiment` làm gì nếu nhánh chưa từng được merge?",
      ["Refuses, to protect the unmerged commits", "Deletes it anyway", "Merges it first", "Renames it"],
      ["Từ chối, để bảo vệ các commit chưa merge", "Vẫn xóa", "Merge nó trước", "Đổi tên nó"], 0,
      "-d is the safe delete; -D forces it.", "-d là xóa an toàn; -D là xóa cưỡng bức."),
    q("When is `git merge feature` a fast-forward?", "Khi nào `git merge feature` là fast-forward?",
      ["When the current branch has no new commits since feature was created", "Always", "When feature has only one commit", "When both branches changed different files"],
      ["Khi nhánh hiện tại không có commit mới nào kể từ khi tạo feature", "Luôn luôn", "Khi feature chỉ có một commit", "Khi hai nhánh sửa các file khác nhau"], 0,
      "Then git only moves the pointer forward; no merge commit is needed.", "Khi đó git chỉ dời con trỏ lên trước; không cần merge commit."),
    q("Which branch name follows a common convention for a bug fix?", "Tên nhánh nào theo quy ước phổ biến cho một bản sửa lỗi?",
      ["fix/revenue-double-count", "Revenue Fix FINAL", "my_branch_2", "main-fix"], None, 0,
      "A prefix (fix/, feature/, hotfix/) plus a short lowercase description.", "Tiền tố (fix/, feature/, hotfix/) cộng mô tả ngắn viết thường."),
], ROOT)

write_quiz("git-branching", 2, "Branches: applied cases", "Làm việc với nhánh: tình huống", [
    q("You committed a new query on `main` by mistake, then ran `git branch feature/churn`. Where is the commit?",
      "Bạn lỡ commit một query mới lên `main`, rồi mới chạy `git branch feature/churn`. Commit đó nằm ở đâu?",
      ["On both main and feature/churn: main still contains it", "Only on feature/churn", "Nowhere, it was lost", "Only on origin"],
      ["Trên cả main và feature/churn: main vẫn chứa nó", "Chỉ trên feature/churn", "Không ở đâu, nó đã mất", "Chỉ trên origin"], 0,
      "The new branch starts at the current commit, which already includes your commit. Create the branch before committing.",
      "Nhánh mới bắt đầu tại commit hiện tại, vốn đã chứa commit của bạn. Hãy tạo nhánh trước khi commit."),
    q("You want to rename the branch `fix-typo` to `fix/dashboard-typo` and keep its commits. Which command?",
      "Bạn muốn đổi tên nhánh `fix-typo` thành `fix/dashboard-typo` và giữ các commit của nó. Dùng lệnh nào?",
      ["git branch -m fix-typo fix/dashboard-typo", "git branch fix/dashboard-typo", "git switch -c fix/dashboard-typo main", "git branch -D fix-typo"], None, 0,
      "-m renames the pointer; the other options create a new branch or delete the work.", "-m đổi tên con trỏ; các lựa chọn khác tạo nhánh mới hoặc xóa mất công việc."),
    q("`git switch main` fails because your uncommitted edits to `report.sql` would be overwritten. Which is NOT a valid way forward?",
      "`git switch main` thất bại vì chỉnh sửa chưa commit trong `report.sql` sẽ bị ghi đè. Cách nào KHÔNG hợp lệ?",
      ["Delete the .git folder", "Commit the edits on the current branch", "Stash the edits with git stash", "Discard the edits with git restore report.sql"],
      ["Xóa thư mục .git", "Commit chỉnh sửa trên nhánh hiện tại", "Cất tạm chỉnh sửa bằng git stash", "Hủy chỉnh sửa bằng git restore report.sql"], 0,
      "Deleting .git destroys the whole history; the other three are normal options.", "Xóa .git là phá hủy toàn bộ lịch sử; ba cách còn lại đều là lựa chọn bình thường."),
    order("Order the steps to finish a feature with a fast-forward.", "Sắp xếp các bước hoàn tất một feature bằng fast-forward.",
          ["git switch main", "git merge --ff-only feature/dedupe", "git branch -d feature/dedupe", "git log --oneline"],
          "Stand on the receiving branch, fast-forward, delete the merged branch, check the history.",
          "Đứng ở nhánh nhận, fast-forward, xóa nhánh đã merge, kiểm tra lịch sử."),
    q("`git status` says `HEAD detached at a3f9c2e` and you made one commit there. How do you keep it?",
      "`git status` báo `HEAD detached at a3f9c2e` và bạn đã tạo một commit ở đó. Làm sao giữ commit này?",
      ["git switch -c rescue-work", "git push", "git stash", "Nothing: detached commits are always kept on main"],
      ["git switch -c rescue-work", "git push", "git stash", "Không cần làm gì: commit ở trạng thái detached luôn được giữ trên main"], 0,
      "Creating a branch gives the commit a name so it is not lost.", "Tạo nhánh để commit có tên, không bị mất."),
], ROOT)

# ================================================================ T4 merging
write_quiz("git-merging-conflicts", 1, "Merging & conflicts: concepts", "Merge & conflict: khái niệm", [
    q("Both `main` and `feature` have new commits. What does `git merge feature` (on main) create?",
      "Cả `main` và `feature` đều có commit mới. `git merge feature` (đứng ở main) tạo ra gì?",
      ["A merge commit with two parents", "A fast-forward", "A copy of each feature commit", "A new branch"],
      ["Một merge commit có hai parent", "Một fast-forward", "Bản sao của từng commit trên feature", "Một nhánh mới"], 0,
      "When both sides moved, git records the join with a merge commit.", "Khi cả hai phía đều có thay đổi, git ghi lại điểm hợp nhất bằng một merge commit."),
    q("When does a merge conflict happen?", "Khi nào xảy ra merge conflict?",
      ["When both branches changed the same lines of a file", "Whenever both branches changed the same file", "Whenever a branch has more than 3 commits", "When the branches have different names"],
      ["Khi cả hai nhánh sửa cùng những dòng của một file", "Bất cứ khi nào hai nhánh cùng sửa một file", "Khi một nhánh có hơn 3 commit", "Khi hai nhánh có tên khác nhau"], 0,
      "Different parts of the same file merge automatically.", "Các phần khác nhau của cùng một file được merge tự động."),
    q("You are on `main` and run `git merge feature`. In the conflict, which version does `--theirs` mean?",
      "Bạn đang ở `main` và chạy `git merge feature`. Trong conflict, `--theirs` là phiên bản nào?",
      ["feature", "main", "The merge base", "origin/main"], None, 0,
      "Ours = the branch you are on; theirs = the branch being merged in.", "Ours = nhánh bạn đang đứng; theirs = nhánh đang được merge vào."),
    q("After editing a conflicted file to its final content, what are the next two steps?", "Sau khi sửa file bị conflict thành nội dung cuối cùng, hai bước tiếp theo là gì?",
      ["git add <file>, then git commit", "git push, then git pull", "git stash, then git stash pop", "git merge --abort, then git commit"],
      ["git add <file>, rồi git commit", "git push, rồi git pull", "git stash, rồi git stash pop", "git merge --abort, rồi git commit"], 0,
      "`git add` marks the file resolved; the commit finishes the merge.", "`git add` đánh dấu file đã xử lý; commit để hoàn tất merge."),
    q("What does `git merge --no-ff feature` guarantee?", "`git merge --no-ff feature` đảm bảo điều gì?",
      ["A merge commit is created even if a fast-forward was possible", "No merge commit is created", "Conflicts are resolved automatically", "The feature branch is deleted"],
      ["Luôn tạo merge commit kể cả khi có thể fast-forward", "Không tạo merge commit", "Conflict được xử lý tự động", "Nhánh feature bị xóa"], 0,
      "It keeps the feature visible as one unit in history.", "Nó giữ feature như một khối rõ ràng trong lịch sử."),
], ROOT)

write_quiz("git-merging-conflicts", 2, "Merging & conflicts: applied cases", "Merge & conflict: tình huống", [
    q("A file contains `<<<<<<< HEAD`, `=======` and `>>>>>>> feature`. You commit it as it is. What is wrong?",
      "Một file chứa `<<<<<<< HEAD`, `=======` và `>>>>>>> feature`. Bạn commit nguyên như vậy. Điều gì sai?",
      ["The conflict markers are committed and the file is broken", "Nothing, git removes the markers on commit", "Git keeps only the HEAD part", "Git keeps only the feature part"],
      ["Conflict marker bị commit và file bị hỏng", "Không sai gì, git tự xóa marker khi commit", "Git chỉ giữ phần HEAD", "Git chỉ giữ phần feature"], 0,
      "Remove the markers and write the final content before `git add`.", "Hãy xóa marker và viết nội dung cuối cùng trước khi `git add`."),
    q("You are on `feature/new-metrics` and run `git merge main`. You want to keep your branch's version of `metrics.yml`. Which command?",
      "Bạn đang ở `feature/new-metrics` và chạy `git merge main`. Bạn muốn giữ phiên bản `metrics.yml` của nhánh mình. Dùng lệnh nào?",
      ["git checkout --ours metrics.yml", "git checkout --theirs metrics.yml", "git restore --staged metrics.yml", "git merge --abort"], None, 0,
      "Here ours = feature/new-metrics (the branch you are on).", "Ở đây ours = feature/new-metrics (nhánh bạn đang đứng)."),
    q("In the middle of a merge with many conflicts you decide to start over. Which command?", "Đang merge dở với nhiều conflict, bạn quyết định làm lại từ đầu. Dùng lệnh nào?",
      ["git merge --abort", "git reset --hard origin/main", "git push --force", "Delete the conflicted files"],
      ["git merge --abort", "git reset --hard origin/main", "git push --force", "Xóa các file bị conflict"], 0,
      "It returns to the state before the merge, without touching other work.", "Lệnh này đưa về trạng thái trước khi merge mà không đụng tới công việc khác."),
    order("Order the steps to resolve a merge conflict.", "Sắp xếp các bước xử lý một merge conflict.",
          ["git merge feature", "Open the file and read both versions", "Write the final content, without markers", "git add <file>", "git commit"],
          "Merge, understand both sides, write the result, mark it resolved, finish the merge.",
          "Merge, hiểu cả hai phía, viết kết quả, đánh dấu đã xử lý, hoàn tất merge.",
          items_vi=["git merge feature", "Mở file và đọc cả hai phiên bản", "Viết nội dung cuối cùng, không còn marker", "git add <file>", "git commit"]),
    q("Two analysts changed the definition of `active_user` differently, causing a conflict. What is the best way to resolve it?",
      "Hai analyst định nghĩa lại `active_user` theo hai cách khác nhau, gây conflict. Cách xử lý tốt nhất là gì?",
      ["Talk to the other author and agree on the business definition before resolving", "Always keep your own version", "Always keep the newest commit", "Delete the metric"],
      ["Trao đổi với người viết kia và thống nhất định nghĩa nghiệp vụ trước khi xử lý", "Luôn giữ phiên bản của mình", "Luôn giữ commit mới nhất", "Xóa metric đó"], 0,
      "A conflict on a metric definition is often a real disagreement, not a text problem.", "Conflict về định nghĩa metric thường là bất đồng thật sự, không chỉ là chuyện văn bản."),
], ROOT)

# ================================================================ T5 remote
write_quiz("git-remote", 1, "Remotes: concepts", "Remote: khái niệm", [
    q("What is `origin/main`?", "`origin/main` là gì?",
      ["Your local, read-only picture of main on the remote, updated by fetch / pull", "The main branch on your computer", "A branch you can commit on directly", "The remote server itself"],
      ["Hình ảnh chỉ đọc trên máy bạn của nhánh main trên remote, được cập nhật khi fetch / pull", "Nhánh main trên máy bạn", "Một nhánh có thể commit trực tiếp", "Chính server remote"], 0,
      "It does not change until you fetch or pull.", "Nó không thay đổi cho tới khi bạn fetch hoặc pull."),
    q("What is the difference between `git fetch` and `git pull`?", "`git fetch` và `git pull` khác nhau thế nào?",
      ["fetch only downloads; pull downloads and integrates into the current branch", "They are identical", "pull only downloads; fetch integrates", "fetch uploads your commits"],
      ["fetch chỉ tải về; pull tải về và tích hợp vào nhánh hiện tại", "Hai lệnh giống hệt nhau", "pull chỉ tải về; fetch thì tích hợp", "fetch đẩy commit của bạn lên"], 0,
      "fetch is always safe; pull changes your branch.", "fetch luôn an toàn; pull thay đổi nhánh của bạn."),
    q("What does `-u` do in `git push -u origin feature/retention`?", "`-u` trong `git push -u origin feature/retention` có tác dụng gì?",
      ["Sets origin/feature/retention as the upstream of the local branch", "Undoes the last push", "Updates all branches", "Pushes untracked files"],
      ["Đặt origin/feature/retention làm upstream của nhánh local", "Hoàn tác lần push trước", "Cập nhật mọi nhánh", "Push các file untracked"], 0,
      "Later `git push` / `git pull` work without arguments.", "Các lần `git push` / `git pull` sau không cần tham số."),
    q("Your push to `main` is rejected with \"fetch first\". Why?", "Lần push lên `main` bị từ chối với thông báo \"fetch first\". Vì sao?",
      ["origin/main has commits you do not have yet", "Your password expired", "main is protected forever", "You have untracked files"],
      ["origin/main có commit mà bạn chưa có", "Mật khẩu đã hết hạn", "main bị khóa vĩnh viễn", "Bạn có file untracked"], 0,
      "Integrate the remote commits (pull) before pushing.", "Hãy tích hợp commit trên remote (pull) trước khi push."),
    q("What does `git pull --rebase` do when both you and the remote have new commits?", "`git pull --rebase` làm gì khi cả bạn và remote đều có commit mới?",
      ["Replays your local commits on top of the remote ones, without a merge commit", "Creates a merge commit", "Deletes your local commits", "Pushes your commits first"],
      ["Đặt lại các commit local của bạn lên trên commit của remote, không tạo merge commit", "Tạo merge commit", "Xóa các commit local", "Push commit của bạn trước"], 0,
      "History stays linear.", "Lịch sử giữ được tuyến tính."),
], ROOT)

write_quiz("git-remote", 2, "Remotes: applied cases", "Remote: tình huống", [
    q("Your push to the shared `main` is rejected. A colleague suggests `git push --force`. Why is that wrong?",
      "Lần push lên `main` dùng chung bị từ chối. Một đồng nghiệp gợi ý `git push --force`. Vì sao làm vậy là sai?",
      ["It overwrites origin/main and deletes your teammates' commits", "It is slower", "It only works on GitHub", "It creates a merge commit"],
      ["Nó ghi đè origin/main và xóa commit của đồng đội", "Nó chậm hơn", "Nó chỉ chạy trên GitHub", "Nó tạo merge commit"], 0,
      "Pull (or pull --rebase) first, then push normally.", "Hãy pull (hoặc pull --rebase) trước, rồi push bình thường."),
    q("A teammate pushed to `main`; you have no local commits. What does `git pull` do?", "Đồng đội đã push lên `main`; bạn không có commit local nào. `git pull` làm gì?",
      ["Fast-forwards your main to origin/main", "Creates a merge commit", "Fails with a conflict", "Deletes the teammate's commit"],
      ["Fast-forward main của bạn tới origin/main", "Tạo merge commit", "Báo lỗi conflict", "Xóa commit của đồng đội"], 0,
      "With no local commits there is nothing to merge.", "Không có commit local thì không có gì cần merge."),
    order("Order a safe routine for starting and sharing a new piece of work.", "Sắp xếp quy trình an toàn để bắt đầu và chia sẻ một đầu việc mới.",
          ["git switch main", "git pull", "git switch -c feature/funnel", "Edit, add, commit", "git push -u origin feature/funnel", "Open a pull request"],
          "Start from the latest main, work on a branch, publish it, ask for review.",
          "Bắt đầu từ main mới nhất, làm trên nhánh riêng, đăng nhánh lên, nhờ review.",
          items_vi=["git switch main", "git pull", "git switch -c feature/funnel", "Sửa file, add, commit", "git push -u origin feature/funnel", "Mở pull request"]),
    q("You want to see what teammates pushed before changing your branch. Which commands?", "Bạn muốn xem đồng đội đã push gì trước khi thay đổi nhánh của mình. Dùng lệnh nào?",
      ["git fetch, then git log --oneline main..origin/main", "git pull", "git push", "git reset --hard origin/main"], None, 0,
      "fetch updates origin/main without touching your branch; the log lists the new commits.", "fetch cập nhật origin/main mà không đụng tới nhánh của bạn; log liệt kê các commit mới."),
    q("Why do data teams review SQL changes through pull requests?", "Vì sao data team review thay đổi SQL qua pull request?",
      ["To catch wrong joins, double counting and definition drift before they reach dashboards", "Because git cannot merge without one", "To make history longer", "To avoid writing commit messages"],
      ["Để bắt lỗi JOIN sai, đếm trùng và định nghĩa bị lệch trước khi lên dashboard", "Vì git không merge được nếu thiếu pull request", "Để lịch sử dài hơn", "Để khỏi phải viết commit message"], 0,
      "Review is a quality gate for analytics logic.", "Review là cửa kiểm soát chất lượng cho logic phân tích."),
], ROOT)

# ================================================================ T6 history tools
write_quiz("git-history-tools", 1, "Rebase, stash, cherry-pick & tags: concepts", "Rebase, stash, cherry-pick & tag: khái niệm", [
    q("What is the difference between `git stash pop` and `git stash apply`?", "`git stash pop` và `git stash apply` khác nhau thế nào?",
      ["pop re-applies and removes the entry; apply re-applies and keeps it", "They are identical", "apply removes the entry; pop keeps it", "pop deletes the changes"],
      ["pop áp dụng lại và xóa mục đó; apply áp dụng lại và giữ mục đó", "Hai lệnh giống hệt nhau", "apply xóa mục; pop giữ mục", "pop xóa các thay đổi"], 0,
      "Use pop for the usual park-and-return flow.", "Dùng pop cho quy trình cất tạm rồi lấy lại thông thường."),
    q("What does `git cherry-pick a3f9c2e` do?", "`git cherry-pick a3f9c2e` làm gì?",
      ["Applies the changes of that commit to the current branch as a new commit", "Moves the commit to another branch and deletes it from the original", "Merges the whole branch of that commit", "Tags the commit"],
      ["Áp dụng thay đổi của commit đó lên nhánh hiện tại dưới dạng một commit mới", "Chuyển commit sang nhánh khác và xóa khỏi nhánh gốc", "Merge cả nhánh chứa commit đó", "Gắn tag cho commit"], 0,
      "The original stays where it was; the copy has a new hash.", "Commit gốc vẫn ở chỗ cũ; bản chép có hash mới."),
    q("On `feature`, what does `git rebase main` do?", "Đứng ở `feature`, `git rebase main` làm gì?",
      ["Replays the feature commits on top of the current main (new hashes)", "Merges feature into main", "Deletes main", "Copies main into a new branch"],
      ["Áp dụng lại các commit của feature lên trên main hiện tại (hash mới)", "Merge feature vào main", "Xóa main", "Sao chép main sang một nhánh mới"], 0,
      "Afterwards main can fast-forward to feature.", "Sau đó main có thể fast-forward tới feature."),
    q("Which commits is it safe to rebase?", "Rebase những commit nào là an toàn?",
      ["Commits that only exist on your side (not pushed / not shared)", "Any commit on main", "Commits teammates already pulled", "Tagged release commits"],
      ["Commit chỉ có ở phía bạn (chưa push / chưa chia sẻ)", "Bất kỳ commit nào trên main", "Commit đồng đội đã pull về", "Commit phát hành đã gắn tag"], 0,
      "Rebase rewrites history: never rewrite what others have.", "Rebase viết lại lịch sử: không bao giờ viết lại thứ người khác đã có."),
    q("What is the main difference between a tag and a branch?", "Khác biệt chính giữa tag và nhánh là gì?",
      ["A tag stays on one commit; a branch moves forward with new commits", "A tag can hold uncommitted changes", "A branch cannot be pushed", "There is no difference"],
      ["Tag luôn đứng yên ở một commit; nhánh tiến lên theo commit mới", "Tag có thể chứa thay đổi chưa commit", "Nhánh không push được", "Không có khác biệt"], 0,
      "That is why tags mark releases.", "Vì vậy tag được dùng để đánh dấu bản phát hành."),
], ROOT)

write_quiz("git-history-tools", 2, "Rebase, stash, cherry-pick & tags: applied cases", "Rebase, stash, cherry-pick & tag: tình huống", [
    order("You are mid-way through an edit when an urgent bug arrives. Order the steps.", "Bạn đang sửa dở thì có lỗi khẩn cấp. Sắp xếp các bước.",
          ["git stash", "git switch -c hotfix/null-check", "Fix, git add, git commit", "git switch main", "git stash pop"],
          "Park the work, fix on its own branch, come back, restore the work.", "Cất tạm công việc, sửa trên nhánh riêng, quay lại, lấy lại công việc."),
    q("`develop` has an unfinished commit and, on top of it, a time-zone fix. Production (`main`) needs only the fix. Which command, on main?",
      "`develop` có một commit chưa xong và, nằm trên nó, một bản sửa múi giờ. Production (`main`) chỉ cần bản sửa. Dùng lệnh nào khi đứng ở main?",
      ["git cherry-pick develop", "git merge develop", "git rebase develop", "git cherry-pick develop~1"], None, 0,
      "`develop` points to its latest commit, the fix; merging would bring the unfinished commit too.", "`develop` trỏ tới commit mới nhất là bản sửa; merge sẽ kéo theo cả commit chưa xong."),
    q("A rebase stops with a conflict in `score.sql`. You fixed the file. What next?", "Rebase dừng lại vì conflict ở `score.sql`. Bạn đã sửa file. Bước tiếp theo là gì?",
      ["git add score.sql, then git rebase --continue", "git commit -m \"fix\" then git push --force", "git merge --continue", "git stash"],
      ["git add score.sql, rồi git rebase --continue", "git commit -m \"fix\" rồi git push --force", "git merge --continue", "git stash"], 0,
      "`git rebase --abort` would cancel the whole rebase instead.", "Còn `git rebase --abort` sẽ hủy toàn bộ lần rebase."),
    q("You tag `v1.2` on `feature/scoring`, then rebase the branch onto main and fast-forward main. Where does `v1.2` point?",
      "Bạn gắn tag `v1.2` trên `feature/scoring`, rồi rebase nhánh lên main và fast-forward main. `v1.2` trỏ tới đâu?",
      ["The old pre-rebase commit, which is not on main", "The new tip of main", "Nowhere: tags are deleted by rebase", "The first commit of the repository"],
      ["Commit cũ trước khi rebase, vốn không nằm trên main", "Đỉnh mới của main", "Không đâu cả: rebase xóa tag", "Commit đầu tiên của repository"], 0,
      "Tags never move: tag after the release commit is in place.", "Tag không bao giờ di chuyển: hãy gắn tag sau khi commit phát hành đã ở đúng vị trí."),
    q("Why tag the commit that produced a published quarterly dashboard?", "Vì sao nên gắn tag cho commit đã tạo ra một dashboard quý đã công bố?",
      ["To reproduce exactly the same numbers later from that version of the code", "To make the dashboard load faster", "Because tags back up the data", "To lock the main branch"],
      ["Để sau này tái tạo đúng các con số từ phiên bản code đó", "Để dashboard tải nhanh hơn", "Vì tag sao lưu dữ liệu", "Để khóa nhánh main"], 0,
      "A tag gives a permanent name to the exact code version.", "Tag đặt một cái tên vĩnh viễn cho đúng phiên bản code đó."),
], ROOT)
