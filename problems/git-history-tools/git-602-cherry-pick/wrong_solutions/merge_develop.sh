# Expected verdict: WA
# Bug: merges develop, which brings the unfinished commit too
# Bug (vi): merge develop, nên lấy luôn commit chưa xong
git merge --no-edit develop
