# Expected verdict: WA
# Bug: sorts ties by name instead of first appearance
# Bug (vi): sắp các thể loại bằng nhau theo tên thay vì thứ tự xuất hiện
from collections import Counter


def top_genres(genres, n):
    return sorted(Counter(genres).most_common(), key=lambda kv: (-kv[1], kv[0]))[:n]
