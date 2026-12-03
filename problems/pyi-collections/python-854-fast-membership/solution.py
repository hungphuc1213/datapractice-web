def clean_view_count(views, banned):
    blocked = set(banned)
    bots = sum(1 for v in views if v in blocked)
    return (len(views) - bots, bots)
