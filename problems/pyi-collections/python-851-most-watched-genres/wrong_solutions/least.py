# Expected verdict: WA
# Bug: takes the last n of most_common(): the least watched
# Bug (vi): lấy n phần tử cuối của most_common(): ít xem nhất
from collections import Counter


def top_genres(genres, n):
    return Counter(genres).most_common()[-n:]
