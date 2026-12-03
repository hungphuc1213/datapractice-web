def count_keyword(reviews, keyword):
    total = 0
    for r in reviews:
        total += r.lower().count(keyword)
    return total
