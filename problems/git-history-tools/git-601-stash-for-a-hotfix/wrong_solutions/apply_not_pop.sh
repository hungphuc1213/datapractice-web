# Expected verdict: WA
# Bug: uses `git stash apply`, which restores the change but keeps the stash entry
# Bug (vi): dùng `git stash apply`, lấy lại thay đổi nhưng vẫn giữ mục trong stash
git stash
git switch -c hotfix/divide-by-zero
echo "SELECT * FROM orders WHERE amount > 0;" > report.sql
git add report.sql
git commit -m "Fix divide by zero"
git switch main
git stash apply
