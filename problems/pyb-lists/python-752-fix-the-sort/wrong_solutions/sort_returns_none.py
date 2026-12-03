# Expected verdict: WA
# Bug: `titles = titles.sort()`: .sort() sorts in place and returns None
# Bug (vi): `titles = titles.sort()`: .sort() sắp xếp tại chỗ và trả về None
def sorted_titles(titles):
    titles = titles.sort()
    return titles
