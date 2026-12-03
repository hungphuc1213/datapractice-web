echo "*.csv" > .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Ignore data files and secrets"
