# Expected verdict: WA
# Bug: pulls with a merge, which adds a merge commit to main
# Bug (vi): pull bằng merge, nên main có thêm một merge commit
git pull --no-rebase --no-edit
git push
