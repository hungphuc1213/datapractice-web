git stash
git switch -c hotfix/divide-by-zero
echo "SELECT * FROM orders WHERE amount > 0;" > report.sql
git add report.sql
git commit -m "Fix divide by zero"
git switch main
git stash pop
