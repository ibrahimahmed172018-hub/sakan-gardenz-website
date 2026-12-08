"""Request/response models."""

import re
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator

EGYPT_MOBILE = re.compile(r"^01[0125]\d{8}$")


class LeadIn(BaseModel):
    """A visitor who registered interest from the website form."""

    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(description="Egyptian mobile, 11 digits, e.g. 01012345678")
    unit: str | None = Field(default=None, max_length=60, description="Apartment of interest")
    payment: str | None = Field(default=None, max_length=40)
    contact_time: str | None = Field(default=None, max_length=40)
    lang: Literal["ar", "en"] = "ar"

    @field_validator("name")
    @classmethod
    def strip_name(cls, v: str) -> str:
        v = " ".join(v.split())
        if len(v) < 2:
            raise ValueError("name is too short")
        return v

    @field_validator("phone")
    @classmethod
    def check_phone(cls, v: str) -> str:
        digits = re.sub(r"\D", "", v)
        if digits.startswith("20") and len(digits) == 12:  # +20 1xxxxxxxxx
            digits = "0" + digits[2:]
        if not EGYPT_MOBILE.match(digits):
            raise ValueError("invalid Egyptian mobile number")
        return digits


class LeadOut(BaseModel):
    ok: bool = True
    received_at: datetime
    whatsapp_url: str


class Health(BaseModel):
    status: Literal["ok"] = "ok"
    app: str
    version: str
    environment: str
