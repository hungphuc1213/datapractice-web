# Expected verdict: WA
# Bug: does not stash: the hotfix overwrites the unfinished change, which is lost
# Bug (vi): không stash: bản hotfix ghi đè lên thay đổi đang làm dở, nên thay đổi đó bị mất
git switch -c hotfix/divide-by-zero
echo "SELECT * FROM orders WHERE amount > 0;" > report.sql
git add report.sql
git commit -m "Fix divide by zero"
git switch main
