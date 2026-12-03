def clean_view_count(views, banned):
    bots = 0
    for v in views:
        if v in banned:
            bots += 1
    return (len(views) - bots, bots)
