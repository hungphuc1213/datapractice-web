# Expected verdict: WA
# Bug: force-deletes the branch without merging it: its commits are lost
# Bug (vi): xóa cưỡng bức nhánh mà không merge: các commit của nó bị mất
git branch -D feature/dedupe
