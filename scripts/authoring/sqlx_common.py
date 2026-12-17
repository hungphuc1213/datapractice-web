# scripts/authoring/sqlx_common.py
"""Small helpers shared by the problem modules of the SQL Fundamentals / Intermediate SQL extension (2026-12-17)."""

from __future__ import annotations

from datetime import date, datetime, timedelta


def ri(rng, a: int, b: int) -> int:
    return int(rng.integers(a, b + 1))


def pick(rng, xs):
    return xs[int(rng.integers(0, len(xs)))]


def d(s: str) -> date:
    return date.fromisoformat(s)


def dt(s: str) -> datetime:
    return datetime.fromisoformat(s)


def iso(x: date | datetime) -> str:
    return x.isoformat(sep=" ") if isinstance(x, datetime) else x.isoformat()


def money(rng, lo: int, hi: int, step: int = 1000) -> int:
    return ri(rng, lo // step, hi // step) * step


def rand_ts(rng, start: date, days: int, hours=(6, 22)) -> datetime:
    day = start + timedelta(days=ri(rng, 0, days - 1))
    return datetime(day.year, day.month, day.day, ri(rng, hours[0], hours[1]), ri(rng, 0, 59), ri(rng, 0, 59))


def size(t: str, small: tuple[int, int], big: tuple[int, int], rng) -> int:
    """Row count: Test case 1 small and readable, the other tests bigger."""
    lo, hi = small if t == "visible" else big
    return ri(rng, lo, hi)
