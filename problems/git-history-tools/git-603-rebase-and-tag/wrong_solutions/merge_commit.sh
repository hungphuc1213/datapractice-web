# Expected verdict: WA
# Bug: merges without rebasing: main gets a merge commit
# Bug (vi): merge mà không rebase: main có thêm merge commit
git switch main
git merge --no-edit feature/scoring
git tag v1.2
