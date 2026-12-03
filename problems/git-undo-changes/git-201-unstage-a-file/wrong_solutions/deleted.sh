# Expected verdict: WA
# Bug: deletes secrets.env from disk instead of only unstaging it
# Bug (vi): xóa luôn secrets.env khỏi ổ đĩa thay vì chỉ bỏ stage
git rm -f secrets.env
git commit -m "Add pipeline config"
