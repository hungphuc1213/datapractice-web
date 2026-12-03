# Expected verdict: WA
# Bug: commits on main first and creates the branch afterwards, so main contains the new commit
# Bug (vi): commit trên main trước rồi mới tạo nhánh, nên main chứa luôn commit mới
echo "SELECT * FROM churned_users;" > churn.sql
git add churn.sql
git commit -m "Add churn report"
git branch feature/churn-report
