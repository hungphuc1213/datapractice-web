# Expected verdict: WA
# Bug: fallback.combine_first(crm) -> the rating genre overrides the CRM value
# Bug (vi): fallback.combine_first(crm) -> thể loại từ đánh giá ghi đè giá trị CRM
import numpy as np
import pandas as pd


def solve(users, ratings, titles):
    crm = pd.Series(np.where(users["user_id"] % 2 == 0, "Drama", None), index=users["user_id"])
    r = ratings.merge(titles[["title_id", "genre"]], on="title_id").sort_values(["user_id", "rating", "title_id"], ascending=[True, False, True])
    fallback = r.drop_duplicates("user_id").set_index("user_id")["genre"]
    fav = fallback.combine_first(crm).reindex(users["user_id"])
    return pd.DataFrame({"user_id": users["user_id"].values, "favourite_genre": fav.values})
