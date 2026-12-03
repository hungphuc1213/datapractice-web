# apps/api/app/services/names.py
"""Public names (audit A2, decision 2026-12-03): what other learners see instead of the full name.

Rule: the display name the learner chose; otherwise the given name (last word, Vietnamese order) plus the initial
of the family name ("Hứa Lý Thị Thảo" -> "Thảo H."); one word as is; nothing -> "Learner XXXX" (first 4 hex of the id).
The email is never used. `public_name_sql` is the same rule in SQL for the ranking / Discuss queries.
Mirrored by publicName() in apps/web/src/lib/format.ts.
"""

from __future__ import annotations

import uuid


def public_name(full_name: str, display_name: str = "", user_id: uuid.UUID | str | None = None) -> str:
    chosen = " ".join((display_name or "").split())
    if chosen:
        return chosen
    parts = (full_name or "").split()
    if not parts:
        return f"Learner {str(user_id or '')[:4].upper()}".rstrip()
    if len(parts) == 1:
        return parts[0]
    return f"{parts[-1]} {parts[0][0].upper()}."


def public_name_sql(alias: str = "u") -> str:
    """SQL expression of public_name() for the users row `alias`."""
    fn = f"btrim(regexp_replace({alias}.full_name, '\\s+', ' ', 'g'))"
    return f"""(CASE
        WHEN btrim({alias}.display_name) <> '' THEN btrim({alias}.display_name)
        WHEN {fn} = '' THEN 'Learner ' || upper(left({alias}.id::text, 4))
        WHEN position(' ' in {fn}) = 0 THEN {fn}
        ELSE regexp_replace({fn}, '^.* ', '') || ' ' || upper(left({fn}, 1)) || '.'
    END)"""
