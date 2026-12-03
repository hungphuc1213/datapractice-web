# Expected verdict: WA
# Bug: Genre average = mean of title averages -> titles with few ratings weigh as much as popular ones
# Bug (vi): Trung bình thể loại = trung bình các trung bình nội dung -> nội dung ít đánh giá nặng ngang nội dung phổ biến
import numpy as np
import pandas as pd


def solve(ratings, titles):
    r = ratings.merge(titles, on="title_id", how="inner")
    t = r.groupby(["title_id", "title_name", "genre"], as_index=False).agg(avg=("rating", "mean"))
    g = t.groupby("genre", as_index=False).agg(avg=("avg", "mean"))
    out = t.merge(g, on="genre", suffixes=("_title", "_genre"))
    out["diff"] = (out["avg_title"] - out["avg_genre"]).round(2)
    out["avg_title"] = out["avg_title"].round(2)
    out["avg_genre"] = out["avg_genre"].round(2)
    return out.sort_values(["diff", "title_id"], ascending=[False, True])[["title_id", "title_name", "genre", "avg_title", "avg_genre", "diff"]]
