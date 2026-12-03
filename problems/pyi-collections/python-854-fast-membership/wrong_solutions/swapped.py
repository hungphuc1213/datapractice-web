# Expected verdict: WA
# Bug: returns (bot_views, clean_views)
# Bug (vi): trả về (lượt_bot, lượt_sạch)
def clean_view_count(views, banned):
    blocked = set(banned)
    bots = sum(1 for v in views if v in blocked)
    return (bots, len(views) - bots)
