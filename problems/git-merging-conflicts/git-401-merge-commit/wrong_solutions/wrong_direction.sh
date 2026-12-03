# Expected verdict: WA
# Bug: merges main into the feature branch instead of the feature into main
# Bug (vi): merge main vào nhánh feature thay vì merge feature vào main
git switch feature/kpi-cards
git merge main -m "Merge KPI cards"
git switch main
