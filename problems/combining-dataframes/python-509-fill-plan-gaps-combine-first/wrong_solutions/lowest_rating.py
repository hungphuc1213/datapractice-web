# Expected verdict: WA
# Bug: Sorts ratings ascending -> picks the lowest-rated title
# Bug (vi): Sắp đánh giá tăng dần -> chọn nội dung bị chấm thấp nhất
import numpy as np
import pandas as pd


def solve(users, ratings, titles):
    crm = pd.Series(np.where(users["user_id"] % 2 == 0, "Drama", None), index=users["user_id"])
    r = ratings.merge(titles[["title_id", "genre"]], on="title_id").sort_values(["user_id", "rating", "title_id"])
    fallback = r.drop_duplicates("user_id").set_index("user_id")["genre"]
    fav = crm.combine_first(fallback).reindex(users["user_id"])
    return pd.DataFrame({"user_id": users["user_id"].values, "favourite_genre": fav.values})
