# apps/api/app/schemas/payments.py
"""Premium checkout by bank transfer (decision 2026-12-01)."""

from __future__ import annotations

import datetime as dt
from typing import Literal

from pydantic import BaseModel, Field, field_validator

Audience = Literal["individual", "student"]
OrderStatus = Literal["pending", "transferred", "paid", "rejected", "cancelled", "expired"]


class PlanPrice(BaseModel):
    months: int
    price: int  # VND


class BankAccount(BaseModel):
    code: str  # short id used in requests, e.g. "ACB"
    name: str  # display name
    bin: str  # NAPAS / VietQR bank id
    account_no: str
    account_name: str


class PaymentConfig(BaseModel):
    enabled: bool  # False when no bank account is configured
    plans: dict[Audience, list[PlanPrice]]
    banks: list[BankAccount]


class OrderIn(BaseModel):
    audience: Audience
    months: Literal[1, 3, 6, 12]
    bank_code: str = Field(min_length=1, max_length=20)
    student_proof: str | None = Field(default=None, max_length=200)
    # Registration form (all required)
    full_name: str = Field(min_length=2, max_length=120)
    email: str = Field(min_length=5, max_length=200, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    phone: str = Field(min_length=9, max_length=20, pattern=r"^(\+84|0)[0-9 .]{8,14}$")
    occupation: str = Field(min_length=2, max_length=120)
    goal: str | None = Field(default=None, max_length=1000)  # "goal when joining the program" (optional)

    @field_validator("full_name", "email", "phone", "occupation", "goal", mode="before")
    @classmethod
    def _strip(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value

    @field_validator("goal")
    @classmethod
    def _empty_goal(cls, value: str | None) -> str | None:
        return value or None


class OrderOut(BaseModel):
    code: str  # transfer memo
    audience: Audience
    months: int
    amount: int
    status: OrderStatus
    bank: BankAccount | None  # None if the account was removed from PAYMENT_BANKS since
    qr_url: str | None
    created_at: dt.datetime
    expires_at: dt.datetime
    transferred_at: dt.datetime | None
    decided_at: dt.datetime | None
    note: str | None


class AdminOrderOut(OrderOut):
    user_email: str
    user_name: str
    student_proof: str | None
    buyer_name: str | None
    buyer_email: str | None
    buyer_phone: str | None
    buyer_occupation: str | None
    buyer_goal: str | None
    premium_until: dt.datetime | None  # the learner's current Premium end (before confirming)


class DecisionIn(BaseModel):
    note: str | None = Field(default=None, max_length=300)


class StudentOtpIn(BaseModel):
    email: str = Field(min_length=5, max_length=200)


class StudentOtpOut(BaseModel):
    email: str
    expires_in: int  # seconds


class StudentVerifyIn(BaseModel):
    email: str = Field(min_length=5, max_length=200)
    code: str = Field(min_length=6, max_length=6, pattern=r"^[0-9]{6}$")


class StudentVerifyOut(BaseModel):
    email: str
    verified: bool
