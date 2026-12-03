# Expected verdict: WA
# Bug: counts distinct users instead of views
# Bug (vi): đếm số người dùng khác nhau thay vì lượt xem
def clean_view_count(views, banned):
    blocked = set(banned)
    users = set(views)
    return (len(users - blocked), len(users & blocked))
