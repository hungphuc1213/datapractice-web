# Expected verdict: WA
# Bug: commits the file with the conflict markers still inside
# Bug (vi): commit file khi vẫn còn conflict marker bên trong
git merge feature/alert-threshold
git add config.yml
git commit -m "Merge alert threshold"
