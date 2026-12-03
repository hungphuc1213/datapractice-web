# Expected verdict: WA
# Bug: key=views only: ties keep heap order, not title A→Z
# Bug (vi): key chỉ có views: bằng nhau theo thứ tự heap, không theo tên A→Z
import heapq


def top_videos(videos):
    best = heapq.nlargest(5, videos, key=lambda v: (v["views"], v["title"]))
    return [(v["title"], v["views"]) for v in best]
