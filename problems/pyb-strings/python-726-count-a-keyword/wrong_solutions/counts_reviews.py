# Expected verdict: WA
# Bug: counts reviews that contain the keyword, not occurrences
# Bug (vi): đếm số đánh giá có từ khóa, không phải số lần xuất hiện
def count_keyword(reviews, keyword):
    return sum(1 for r in reviews if keyword in r.lower())
