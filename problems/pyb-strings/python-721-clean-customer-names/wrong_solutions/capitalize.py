# Expected verdict: WA
# Bug: uses capitalize(): only the first word gets a capital letter
# Bug (vi): dùng capitalize(): chỉ từ đầu tiên được viết hoa
def clean_names(names):
    return [" ".join(name.split()).capitalize() for name in names]
