# Expected verdict: WA
# Bug: key=title: the 5 last titles alphabetically, not the most viewed
# Bug (vi): key=title: lấy 5 tên cuối bảng chữ cái, không phải nhiều lượt xem nhất
import heapq


def top_videos(videos):
    return [(v["title"], v["views"]) for v in heapq.nlargest(5, videos, key=lambda v: v["title"])]
