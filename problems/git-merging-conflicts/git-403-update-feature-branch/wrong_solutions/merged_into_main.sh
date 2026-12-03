# Expected verdict: WA
# Bug: merges the feature into main instead of updating the feature branch
# Bug (vi): merge feature vào main thay vì cập nhật nhánh feature
git switch main
git merge feature/new-metrics
git checkout --ours metrics.yml
git add metrics.yml
git commit -m "Merge main into feature/new-metrics"
