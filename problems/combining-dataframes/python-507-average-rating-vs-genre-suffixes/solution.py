import numpy as np
import pandas as pd


def solve(ratings, titles):
    r = ratings.merge(titles, on="title_id", how="inner")
    t = r.groupby(["title_id", "title_name", "genre"], as_index=False).agg(avg=("rating", "mean"))
    g = r.groupby("genre", as_index=False).agg(avg=("rating", "mean"))
    out = t.merge(g, on="genre", suffixes=("_title", "_genre"))
    out["diff"] = (out["avg_title"] - out["avg_genre"]).round(2)
    out["avg_title"] = out["avg_title"].round(2)
    out["avg_genre"] = out["avg_genre"].round(2)
    return out.sort_values(["diff", "title_id"], ascending=[False, True])[["title_id", "title_name", "genre", "avg_title", "avg_genre", "diff"]]
