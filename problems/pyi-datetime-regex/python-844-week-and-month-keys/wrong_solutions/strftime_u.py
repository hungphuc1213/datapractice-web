# Expected verdict: WA
# Bug: uses %U (weeks starting on Sunday, week 0 at New Year) instead of ISO weeks
# Bug (vi): dùng %U (tuần bắt đầu Chủ nhật, có tuần 0) thay vì tuần ISO
from datetime import date


def period_keys(dates):
    return [(date.fromisoformat(d).strftime("%Y-W%U"), d[:7]) for d in dates]
