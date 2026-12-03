# Expected verdict: WA
# Bug: keeps `--ours` (main's version) instead of `--theirs`
# Bug (vi): giữ `--ours` (phiên bản của main) thay vì `--theirs`
git merge feature/alert-threshold
git checkout --ours config.yml
git add config.yml
git commit -m "Merge alert threshold"
