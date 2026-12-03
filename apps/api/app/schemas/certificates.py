# apps/api/app/schemas/certificates.py
"""Certificates (audit B7): issued server-side, verifiable by id."""

from __future__ import annotations

import datetime as dt
from typing import Literal

from pydantic import BaseModel

CertKind = Literal["course", "topic"]


class CertificateOut(BaseModel):
    id: str  # public verification id, e.g. LY-7K3M9QX2
    kind: CertKind
    ref: str  # course key or topic slug
    title: str
    holder: str  # full name as printed on the certificate
    issued_at: dt.datetime  # when the work was completed (last solve / lesson)


class CertificateVerifyOut(BaseModel):
    valid: bool
    certificate: CertificateOut | None = None
