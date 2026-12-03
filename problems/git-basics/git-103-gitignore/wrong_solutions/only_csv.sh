# Expected verdict: WA
# Bug: ignores CSV files but forgets `.env`, so the secret file stays visible
# Bug (vi): bỏ qua file CSV nhưng quên `.env`, nên file secret vẫn hiện ra
echo "*.csv" > .gitignore
git add .gitignore
git commit -m "Ignore data files and secrets"
