# apps/api/app/api/v1/notes.py
"""GET /api/notes, GET|PUT /api/notes/{slug} (an empty body deletes the note)."""

from __future__ import annotations

from fastapi import APIRouter

from app.api.deps import CurrentUser, LangDep, SessionDep
from app.core.errors import not_found
from app.schemas.account import NoteIn, NoteListItem, NoteOut
from app.services import notes

router = APIRouter(prefix="/notes", tags=["notes"])


@router.get("", response_model=list[NoteListItem])
async def list_notes(user: CurrentUser, session: SessionDep, lang: LangDep) -> list[NoteListItem]:
    return await notes.list_notes(session, user.id, lang)


@router.get("/{slug}", response_model=NoteOut)
async def get_note(slug: str, user: CurrentUser, session: SessionDep) -> NoteOut:
    return await notes.get_note(session, user.id, slug)


@router.put("/{slug}", response_model=NoteOut)
async def save_note(slug: str, body: NoteIn, user: CurrentUser, session: SessionDep) -> NoteOut:
    saved = await notes.save_note(session, user.id, slug, body.body)
    if saved is None:
        raise not_found("Problem")
    return saved
