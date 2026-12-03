# Expected verdict: WA
# Bug: reverts the last commit (README) instead of the one before it
# Bug (vi): revert commit cuối (README) thay vì commit ngay trước nó
git revert --no-edit HEAD
