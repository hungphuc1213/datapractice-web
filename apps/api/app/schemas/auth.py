# apps/api/app/schemas/auth.py
from __future__ import annotations

import datetime as dt
import uuid
from typing import Literal

from pydantic import BaseModel, EmailStr, Field


class LoginIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=256)


# Drawn profile covers (migration 0026; web: components/profile/covers.tsx).
CoverTemplate = Literal["mountains", "waves", "aurora", "grid", "sunset", "confetti"]


class UserOut(BaseModel):
    id: uuid.UUID
    email: str
    full_name: str
    display_name: str = ""  # chosen public name ("" = derived)
    public_name: str = ""  # what other learners see (rankings, Discuss): display_name or "Thảo N."
    name_confirmed: bool = True  # False until the learner checked their names once (first sign-in prompt)
    consent_required: bool = False  # True until the current privacy notice is accepted (web: ConsentGate)
    role: Literal["student", "admin"]
    plan: Literal["free", "premium"] = "free"
    premium_until: dt.datetime | None = None
    has_premium: bool = False  # premium plan still valid, or admin
    has_password: bool = True  # False for Google / GitHub accounts
    created_at: dt.datetime | None = None
    # Profile photo version (unix seconds) for GET /api/auth/me/avatar?v=...; None = no photo (initials shown).
    avatar_version: int | None = None
    # Profile cover: drawn template name, and the uploaded image version (GET /api/auth/me/cover?v=...); None = template.
    cover_template: CoverTemplate = "mountains"
    cover_version: int | None = None


class ConsentIn(BaseModel):
    """Consent is a clear action: only an explicit `true` is accepted."""

    agreed: Literal[True]


class CoverIn(BaseModel):
    """3:1 cover re-encoded by the browser, as a data URL (≤ 1.5 MB decoded, JPEG / PNG / WebP)."""

    image: str = Field(min_length=20, max_length=2_200_000)


class CoverTemplateIn(BaseModel):
    template: CoverTemplate


class AvatarIn(BaseModel):
    """Square photo re-encoded by the browser, as a data URL (≤ 512 KB decoded, JPEG / PNG / WebP)."""

    image: str = Field(min_length=20, max_length=800_000)


class ProvidersOut(BaseModel):
    google: bool
    github: bool


class ForgotPasswordIn(BaseModel):
    email: EmailStr


class ResetTokenIn(BaseModel):
    token: str = Field(min_length=1, max_length=128)


class ResetPasswordIn(ResetTokenIn):
    new_password: str = Field(min_length=8, max_length=256)


class ResetTokenStatus(BaseModel):
    valid: bool  # unknown, used and expired links all answer False
