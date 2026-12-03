# Expected verdict: WA
# Bug: creates a new branch from main instead of renaming: the fix commit is not on it and fix-typo still exists
# Bug (vi): tạo nhánh mới từ main thay vì đổi tên: nhánh mới không có commit sửa lỗi và fix-typo vẫn còn
git branch fix/dashboard-typo main
git branch -d old-experiment
