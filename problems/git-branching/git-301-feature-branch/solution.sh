git switch -c feature/churn-report
echo "SELECT * FROM churned_users;" > churn.sql
git add churn.sql
git commit -m "Add churn report"
git switch main
