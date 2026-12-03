# apps/api/app/schemas/activity.py
"""Practice calendar: what the learner did on each day (architecture §5, problems page sidebar)."""

from __future__ import annotations

import datetime as dt

from pydantic import BaseModel


class ActivityDay(BaseModel):
    date: dt.date
    runs: int  # Run presses (sample data only)
    submissions: int  # Submit presses
    solved: int  # distinct problems with an Accepted submit that day


class ActivityOut(BaseModel):
    from_date: dt.date
    to_date: dt.date
    timezone: str
    days: list[ActivityDay]  # only days with activity, ascending
    current_streak: int  # consecutive days with >= 1 submit, ending today (or yesterday)
    total_solved: int  # distinct problems solved, all time
