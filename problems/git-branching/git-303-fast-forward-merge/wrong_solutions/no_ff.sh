# Expected verdict: WA
# Bug: uses `--no-ff`, which creates a merge commit instead of fast-forwarding
# Bug (vi): dùng `--no-ff`, tạo merge commit thay vì fast-forward
git merge --no-ff --no-edit feature/dedupe
git branch -d feature/dedupe
