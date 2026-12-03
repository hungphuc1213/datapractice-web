# Expected verdict: WA
# Bug: commits without unstaging, so the secret file enters the history
# Bug (vi): commit mà không bỏ stage, nên file secret đi vào lịch sử
git commit -m "Add pipeline config"
