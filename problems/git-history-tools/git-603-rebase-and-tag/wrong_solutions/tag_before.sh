# Expected verdict: WA
# Bug: tags before rebasing, so v1.2 points to the old commit of the feature branch
# Bug (vi): gắn tag trước khi rebase, nên v1.2 trỏ tới commit cũ của nhánh feature
git tag v1.2
git rebase main
git switch main
git merge --ff-only feature/scoring
