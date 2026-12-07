# apps/api/app/api/v1/certificates.py
"""Certificates (audit B7): whole courses only (2026-12-03, round 3).

GET  /api/certificates                    my issued certificates
POST /api/certificates/course/{ref}       issue (idempotent) when the server confirms the course is complete
                                          (/topic/... -> 422: topic certificates were withdrawn)
GET  /api/certificates/verify/{id}        public check: valid + holder, title, date (no email, no other data)
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Path

from app.api.deps import CurrentUser, SessionDep
from app.core.errors import ApiError, not_found
from app.schemas.certificates import CertificateOut, CertificateVerifyOut, CertKind
from app.services import certificates

router = APIRouter(prefix="/certificates", tags=["certificates"])


@router.get("", response_model=list[CertificateOut])
async def my_certificates(user: CurrentUser, session: SessionDep) -> list[CertificateOut]:
    return await certificates.mine(session, user.id)


@router.get("/verify/{cert_id}", response_model=CertificateVerifyOut)
async def verify(cert_id: Annotated[str, Path(max_length=20)], session: SessionDep) -> CertificateVerifyOut:
    cert = await certificates.verify(session, cert_id)
    return CertificateVerifyOut(valid=cert is not None, certificate=cert)


@router.post("/{kind}/{ref}", response_model=CertificateOut)
async def issue(kind: CertKind, ref: str, user: CurrentUser, session: SessionDep) -> CertificateOut:
    result = await certificates.issue(session, user.id, kind, ref)
    if result is None:
        raise not_found("Course")
    if result is False:
        raise ApiError(409, "not_completed", "Finish every problem / lesson of the course first")
    return result
