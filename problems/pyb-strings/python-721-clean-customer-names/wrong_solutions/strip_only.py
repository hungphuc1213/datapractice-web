# Expected verdict: WA
# Bug: only strip(): the extra spaces **inside** the name stay
# Bug (vi): chỉ dùng strip(): khoảng trắng thừa **bên trong** tên vẫn còn
def clean_names(names):
    return [name.strip().title() for name in names]
