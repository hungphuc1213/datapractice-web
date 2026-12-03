# Expected verdict: WA
# Bug: keeps main's version (`--theirs`): your new definition is lost
# Bug (vi): giữ phiên bản của main (`--theirs`): định nghĩa mới của bạn bị mất
git merge main
git checkout --theirs metrics.yml
git add metrics.yml
git commit -m "Merge main into feature/new-metrics"
