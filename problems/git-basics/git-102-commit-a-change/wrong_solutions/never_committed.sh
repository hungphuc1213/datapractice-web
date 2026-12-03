# Expected verdict: WA
# Bug: stages the change but never runs `git commit`, so the history does not change
# Bug (vi): stage thay đổi nhưng không chạy `git commit`, nên lịch sử không thay đổi
echo "-- reviewed by finance" >> report.sql
git add report.sql
