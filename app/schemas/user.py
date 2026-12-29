
from datetime import datetime
from uuid import UUID
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import BaseModel, ConfigDict, Field, field_validator


class UserCreate(BaseModel):
    telegram_id: int = Field(gt=0)

    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    timezone: str = Field(
        default="America/Sao_Paulo",
        min_length=1,
        max_length=64
    )

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    @field_validator("timezone")
    @classmethod
    def validate_timezone(cls, value: str) -> str:
        try:
            ZoneInfo(value)
        except (ZoneInfoNotFoundError, ValueError):
            raise ValueError("Fuso horário inválido.")

        return value


class UserResponse(BaseModel):
    id: UUID
    telegram_id: int
    name: str | None
    timezone: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
