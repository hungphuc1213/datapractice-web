import heapq


def top_videos(videos):
    best = heapq.nlargest(5, videos, key=lambda v: (v["views"], [-ord(c) for c in v["title"]]))
    return [(v["title"], v["views"]) for v in best]
