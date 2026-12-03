# Expected verdict: WA
# Bug: does the work correctly but does not switch back to main
# Bug (vi): làm đúng nhưng không chuyển về main
git switch -c feature/churn-report
echo "SELECT * FROM churned_users;" > churn.sql
git add churn.sql
git commit -m "Add churn report"
