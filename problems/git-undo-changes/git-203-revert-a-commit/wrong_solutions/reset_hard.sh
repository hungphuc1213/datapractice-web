# Expected verdict: WA
# Bug: uses `git reset --hard`, which deletes the last two commits from history instead of adding a revert commit
# Bug (vi): dùng `git reset --hard`, xóa luôn hai commit cuối khỏi lịch sử thay vì thêm một commit revert
git reset --hard HEAD~2
