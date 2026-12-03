from collections import Counter


def top_genres(genres, n):
    return Counter(genres).most_common(n)
