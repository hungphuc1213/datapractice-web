# Expected verdict: WA
# Bug: uses `>` instead of `>>`, which replaces the whole file instead of appending
# Bug (vi): dùng `>` thay vì `>>`, nên ghi đè cả file thay vì thêm vào cuối
echo "-- reviewed by finance" > report.sql
git add report.sql
git commit -m "Mark report as reviewed"
