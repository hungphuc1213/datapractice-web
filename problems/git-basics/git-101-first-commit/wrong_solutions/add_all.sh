# Expected verdict: WA
# Bug: stages everything with `git add .`, so the scratch file is committed too
# Bug (vi): stage tất cả bằng `git add .`, nên file nháp cũng bị commit
git add .
git commit -m "Add revenue report"
