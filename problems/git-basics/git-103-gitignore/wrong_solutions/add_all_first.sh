# Expected verdict: WA
# Bug: runs `git add .` before writing .gitignore: the CSV files and .env are staged and committed anyway
# Bug (vi): chạy `git add .` trước khi viết .gitignore: các file CSV và .env vẫn bị stage và commit
git add .
echo "*.csv" > .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Ignore data files and secrets"
