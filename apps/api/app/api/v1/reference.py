# apps/api/app/api/v1/reference.py
"""DAX formula summary of Intermediate Power BI: names for everyone, code and notes for Premium / admins."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Response
from pydantic import BaseModel
from sqlalchemy import text

from app import dax_reference as ref
from app.api.deps import LangDep, OptionalUser, SessionDep
from app.services.access import has_premium

router = APIRouter(prefix="/reference", tags=["reference"])


class DaxFormulaOut(BaseModel):
    name: str
    use: str
    code: str  # "" when locked
    note: str  # "" when locked or when there is no usual mistake
    desktop: bool


class DaxSectionOut(BaseModel):
    slug: str
    title: str
    has_lesson: bool
    formulas: list[DaxFormulaOut]


class DaxReferenceOut(BaseModel):
    access: Literal["full", "locked"]
    count: int
    sections: list[DaxSectionOut]


@router.get("/dax", response_model=DaxReferenceOut)
async def dax(user: OptionalUser, session: SessionDep, lang: LangDep, response: Response) -> DaxReferenceOut:
    response.headers["Cache-Control"] = "private, no-store"  # depends on the viewer's plan
    full, vi = has_premium(user), lang == "vi"
    rows = await session.execute(
        text("SELECT slug FROM topics WHERE is_published AND slug = ANY(:slugs)"), {"slugs": [s.slug for s in ref.SECTIONS]}
    )
    published = {r[0] for r in rows}
    return DaxReferenceOut(
        access="full" if full else "locked",
        count=ref.FORMULA_COUNT,
        sections=[
            DaxSectionOut(
                slug=s.slug,
                title=s.title_vi if vi else s.title,
                has_lesson=s.slug in published,
                formulas=[
                    DaxFormulaOut(
                        name=f.name_vi if vi else f.name,
                        use=f.use_vi if vi else f.use,
                        code=f.code if full else "",
                        note=(f.note_vi if vi else f.note) if full else "",
                        desktop=f.desktop,
                    )
                    for f in s.formulas
                ],
            )
            for s in ref.SECTIONS
        ],
    )
