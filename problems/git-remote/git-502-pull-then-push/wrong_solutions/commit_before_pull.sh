# Expected verdict: WA
# Bug: commits before pulling: `git pull` then adds a merge commit to main instead of a straight history
# Bug (vi): commit trước khi pull: `git pull` sau đó tạo thêm một merge commit trên main thay vì lịch sử thẳng
echo "Reviewed sales query" > notes.md
git add notes.md
git commit -m "Add review notes"
git pull --no-edit
git push
